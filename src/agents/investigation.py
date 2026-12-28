import json
import logging
import os
from pathlib import Path

from opentelemetry import trace
from opentelemetry.trace import Status, StatusCode

DATA = Path(__file__).resolve().parents[2] / 'data' / 'synthetic'
logger = logging.getLogger('frontierops')
tracer = trace.get_tracer(__name__)

def load_incident(incident_id: str) -> dict | None:
    # Whitelist known IDs: never interpolate untrusted paths.
    if incident_id != 'INC-2027-001':
        return None
    return json.loads((DATA / 'INC-2027-001.json').read_text())

def local_report(incident: dict) -> dict:
    return {
        'incident_id': incident['incident_id'],
        'mode': 'local-deterministic',
        'summary': 'Latency increased following a release; database connection waits are a possible contributor, not a confirmed root cause.',
        'findings': [
            {'statement': 'Latency increased after deployment.', 'evidence_ids': ['EV-001','EV-002']},
            {'statement': 'Database connection pool waits may contribute.', 'evidence_ids': ['EV-003']},
            {'statement': 'Infrastructure CPU and memory do not indicate saturation in this dataset.', 'evidence_ids': ['EV-004']}
        ],
        'recommended_next_steps': ['Review release changes and database pool settings.', 'Compare connection wait metrics before and after release.', 'Request human approval before any rollback or configuration change.'],
        'limitations': ['Synthetic evidence only.', 'Causality is not established.']
    }


def _validate_evidence_references(item: dict, allowed: set[str]) -> None:
    evidence_ids = item.get('evidence_ids')
    if evidence_ids is not None and (
        not isinstance(evidence_ids, list)
        or not all(isinstance(evidence_id, str) for evidence_id in evidence_ids)
        or not set(evidence_ids).issubset(allowed)
    ):
        raise ValueError('Foundry response contains invalid evidence references')


def _normalize_text(value: object, field_name: str, allowed: set[str]) -> str:
    if isinstance(value, str):
        return value
    if isinstance(value, dict) and isinstance(value.get('statement'), str):
        _validate_evidence_references(value, allowed)
        return value['statement']
    raise ValueError(f'Foundry response field {field_name} must be text or a statement object')


def _normalize_text_list(value: object, field_name: str, allowed: set[str]) -> list[str]:
    if not isinstance(value, list):
        raise ValueError(f'Foundry response field {field_name} must be a list')

    normalized = []
    for item in value:
        if isinstance(item, str):
            normalized.append(item)
        elif isinstance(item, dict) and isinstance(item.get('statement'), str):
            _validate_evidence_references(item, allowed)
            normalized.append(item['statement'])
        else:
            raise ValueError(
                f'Foundry response field {field_name} items must be text or statement objects'
            )
    return normalized


def investigate(incident: dict) -> dict:
    endpoint = os.getenv('FOUNDRY_OPENAI_ENDPOINT')
    model = os.getenv('FOUNDRY_MODEL_DEPLOYMENT')
    if not endpoint and not model:
        return local_report(incident)
    if not endpoint or not model:
        raise RuntimeError(
            'FOUNDRY_OPENAI_ENDPOINT and FOUNDRY_MODEL_DEPLOYMENT must be configured together'
        )

    from azure.core.exceptions import AzureError
    from azure.identity import DefaultAzureCredential, get_bearer_token_provider
    from openai import OpenAI, OpenAIError

    provider = get_bearer_token_provider(DefaultAzureCredential(), 'https://ai.azure.com/.default')
    output_schema = {
        'type': 'object',
        'properties': {
            'summary': {'type': 'string'},
            'findings': {
                'type': 'array',
                'items': {
                    'type': 'object',
                    'properties': {
                        'statement': {'type': 'string'},
                        'evidence_ids': {
                            'type': 'array',
                            'items': {'type': 'string'},
                        },
                    },
                    'required': ['statement', 'evidence_ids'],
                    'additionalProperties': False,
                },
            },
            'recommended_next_steps': {
                'type': 'array',
                'items': {'type': 'string'},
            },
            'limitations': {
                'type': 'array',
                'items': {'type': 'string'},
            },
        },
        'required': ['summary', 'findings', 'recommended_next_steps', 'limitations'],
        'additionalProperties': False,
    }
    try:
        client = OpenAI(base_url=endpoint.rstrip('/') + '/openai/v1/', api_key=provider)
        with tracer.start_as_current_span('frontierops.foundry.inference') as span:
            span.set_attribute('frontierops.incident.id', incident['incident_id'])
            span.set_attribute('gen_ai.system', 'azure.ai.foundry')
            span.set_attribute('gen_ai.request.model', model)
            try:
                response = client.responses.create(
                    model=model,
                    instructions=('You are a read-only incident analyst. Use ONLY supplied evidence. '
                                  'Cite evidence IDs for every finding; distinguish hypotheses from facts. '
                                  'Never claim remediation was performed. Keep the summary, next steps, '
                                  'and limitations concise.'),
                    input=json.dumps(incident),
                    text={
                        'format': {
                            'type': 'json_schema',
                            'name': 'incident_investigation',
                            'schema': output_schema,
                            'strict': True,
                        }
                    },
                )
            except (AzureError, OpenAIError) as exc:
                span.set_status(Status(StatusCode.ERROR))
                span.set_attribute('error.type', type(exc).__name__)
                logger.error(
                    'Foundry inference failed',
                    extra={
                        'incident_id': incident['incident_id'],
                        'model': model,
                        'error_type': type(exc).__name__,
                    },
                )
                raise RuntimeError(f'Foundry inference request failed: {exc}') from exc
            span.set_attribute('frontierops.inference.status', 'completed')
            logger.info(
                'Foundry inference completed',
                extra={'incident_id': incident['incident_id'], 'model': model},
            )
    except (AzureError, OpenAIError) as exc:
        raise RuntimeError(f'Foundry inference request failed: {exc}') from exc

    text = response.output_text
    try:
        report = json.loads(text)
    except json.JSONDecodeError:
        raise ValueError('Foundry response was not valid JSON')
    required = {'summary','findings','recommended_next_steps','limitations'}
    if not isinstance(report, dict) or not required.issubset(report):
        raise ValueError('Foundry response missing required fields')

    allowed = {e['id'] for e in incident['evidence']}
    report['summary'] = _normalize_text(report['summary'], 'summary', allowed)
    report['recommended_next_steps'] = _normalize_text_list(
        report['recommended_next_steps'], 'recommended_next_steps', allowed
    )
    report['limitations'] = _normalize_text_list(report['limitations'], 'limitations', allowed)

    if not isinstance(report['findings'], list):
        raise ValueError('Foundry response field findings must be a list')

    for finding in report['findings']:
        if (
            not isinstance(finding, dict)
            or not isinstance(finding.get('statement'), str)
            or not finding['statement']
            or not isinstance(finding.get('evidence_ids'), list)
            or not finding['evidence_ids']
        ):
            raise ValueError('Foundry finding lacks valid evidence references')
        _validate_evidence_references(finding, allowed)
    return {'incident_id': incident['incident_id'], 'mode': 'foundry', **report}
