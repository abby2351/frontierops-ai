import json
import os
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / 'data' / 'synthetic'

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

def investigate(incident: dict) -> dict:
    endpoint = os.getenv('FOUNDRY_PROJECT_ENDPOINT')
    model = os.getenv('FOUNDRY_MODEL_DEPLOYMENT')
    if not (endpoint and model):
        return local_report(incident)
    from azure.identity import DefaultAzureCredential, get_bearer_token_provider
    from openai import OpenAI
    provider = get_bearer_token_provider(DefaultAzureCredential(), 'https://ai.azure.com/.default')
    client = OpenAI(base_url=endpoint.rstrip('/') + '/openai/v1/', api_key=provider)
    response = client.responses.create(
        model=model,
        instructions=('You are a read-only incident analyst. Use ONLY supplied evidence. '
                      'Cite evidence IDs for every finding; distinguish hypotheses from facts. '
                      'Never claim remediation was performed. Output concise JSON with keys '
                      'summary, findings, recommended_next_steps, limitations. '
                      'Each finding must contain statement and evidence_ids.'),
        input=json.dumps(incident),
    )
    text = response.output_text
    try:
        report = json.loads(text)
    except json.JSONDecodeError:
        raise ValueError('Foundry response was not valid JSON')
    required = {'summary','findings','recommended_next_steps','limitations'}
    if not isinstance(report,dict) or not required.issubset(report):
        raise ValueError('Foundry response missing required fields')
    allowed = {e['id'] for e in incident['evidence']}
    for finding in report['findings']:
        if not isinstance(finding,dict) or not finding.get('evidence_ids') or not set(finding['evidence_ids']).issubset(allowed):
            raise ValueError('Foundry finding lacks valid evidence references')
    return {'incident_id': incident['incident_id'], 'mode': 'foundry', **report}
