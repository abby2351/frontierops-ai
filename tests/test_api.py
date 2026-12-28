import json
import sys
from types import ModuleType, SimpleNamespace

import pytest
from fastapi.testclient import TestClient
from src.agents.investigation import investigate, load_incident
from src.api.main import app
from src.security.entra_auth import require_access_token

client = TestClient(app)


@pytest.fixture(autouse=True)
def authorize_api_test_requests():
    app.dependency_overrides[require_access_token] = lambda: None
    yield
    app.dependency_overrides.pop(require_access_token, None)


class _RecordingSpan:
    def __init__(self):
        self.attributes = {}
        self.status = None

    def __enter__(self):
        return self

    def __exit__(self, *_args):
        del _args
        return False

    def set_attribute(self, name, value):
        self.attributes[name] = value

    def set_status(self, status):
        self.status = status


class _RecordingTracer:
    def __init__(self):
        self.spans = []

    def start_as_current_span(self, _name):
        del _name
        span = _RecordingSpan()
        self.spans.append(span)
        return span


def _install_foundry_mocks(monkeypatch, response_text, calls):
    azure_package = ModuleType('azure')
    core_package = ModuleType('azure.core')
    exceptions_module = ModuleType('azure.core.exceptions')
    identity_module = ModuleType('azure.identity')
    openai_module = ModuleType('openai')
    for package in (azure_package, core_package):
        setattr(package, '__path__', [])

    class AzureError(Exception):
        pass

    class OpenAIError(Exception):
        pass

    class FakeCredential:
        pass

    def get_bearer_token_provider(credential, scope):
        calls['credential'] = credential
        calls['scope'] = scope
        return lambda: 'test-token'

    class FakeOpenAI:
        def __init__(self, *, base_url, api_key):
            calls['base_url'] = base_url
            calls['api_key'] = api_key
            self.responses = SimpleNamespace(create=self.create)

        def create(self, **kwargs):
            calls['request'] = kwargs
            return SimpleNamespace(output_text=response_text)

    exceptions_module.AzureError = AzureError
    identity_module.DefaultAzureCredential = FakeCredential
    identity_module.get_bearer_token_provider = get_bearer_token_provider
    openai_module.OpenAI = FakeOpenAI
    openai_module.OpenAIError = OpenAIError
    core_package.exceptions = exceptions_module
    azure_package.core = core_package
    azure_package.identity = identity_module
    for name, module in (
        ('azure', azure_package),
        ('azure.core', core_package),
        ('azure.core.exceptions', exceptions_module),
        ('azure.identity', identity_module),
        ('openai', openai_module),
    ):
        monkeypatch.setitem(sys.modules, name, module)


def test_health():
    assert client.get('/health').json()['status'] == 'ok'


def test_missing():
    assert client.get('/incidents/unknown').status_code == 404


def test_investigation_uses_local_mode_without_foundry(monkeypatch):
    monkeypatch.delenv('FOUNDRY_OPENAI_ENDPOINT', raising=False)
    monkeypatch.delenv('FOUNDRY_MODEL_DEPLOYMENT', raising=False)
    response = client.post('/investigations/INC-2027-001')
    assert response.status_code == 200
    report = response.json()
    assert report['mode'] == 'local-deterministic'
    assert all(f['evidence_ids'] for f in report['findings'])


def test_investigation_records_metadata_only_span(monkeypatch):
    import src.api.main as api_module

    monkeypatch.delenv('FOUNDRY_OPENAI_ENDPOINT', raising=False)
    monkeypatch.delenv('FOUNDRY_MODEL_DEPLOYMENT', raising=False)
    tracer = _RecordingTracer()
    monkeypatch.setattr(api_module, 'tracer', tracer)

    response = client.post('/investigations/INC-2027-001')

    assert response.status_code == 200
    assert len(tracer.spans) == 1
    assert tracer.spans[0].attributes == {
        'frontierops.incident.id': 'INC-2027-001',
        'frontierops.investigation.mode': 'local-deterministic',
        'frontierops.investigation.finding_count': 3,
    }


def test_investigation_rejects_incomplete_foundry_configuration(monkeypatch):
    monkeypatch.setenv('FOUNDRY_OPENAI_ENDPOINT', 'https://example.openai.azure.com')
    monkeypatch.delenv('FOUNDRY_MODEL_DEPLOYMENT', raising=False)
    response = client.post('/investigations/INC-2027-001')
    assert response.status_code == 502


def test_foundry_inference_uses_v1_endpoint_and_validates_evidence(monkeypatch):
    import src.agents.investigation as investigation_module

    incident = load_incident('INC-2027-001')
    assert incident is not None
    evidence_id = incident['evidence'][0]['id']
    response_text = json.dumps({
        'summary': 'Investigation summary',
        'findings': [{'statement': 'Observed evidence.', 'evidence_ids': [evidence_id]}],
        'recommended_next_steps': ['Review the evidence.'],
        'limitations': ['Synthetic evidence only.'],
    })
    calls = {}
    tracer = _RecordingTracer()
    monkeypatch.setattr(investigation_module, 'tracer', tracer)
    _install_foundry_mocks(monkeypatch, response_text, calls)
    monkeypatch.setenv('FOUNDRY_OPENAI_ENDPOINT', 'https://example.openai.azure.com/')
    monkeypatch.setenv('FOUNDRY_MODEL_DEPLOYMENT', 'gpt-5.2')

    report = investigate(incident)

    assert report['mode'] == 'foundry'
    assert calls['base_url'] == 'https://example.openai.azure.com/openai/v1/'
    assert calls['scope'] == 'https://ai.azure.com/.default'
    assert calls['api_key']() == 'test-token'
    assert calls['request']['model'] == 'gpt-5.2'
    assert json.loads(calls['request']['input']) == incident
    response_format = calls['request']['text']['format']
    assert response_format['type'] == 'json_schema'
    assert response_format['strict'] is True
    assert response_format['schema']['properties']['summary']['type'] == 'string'
    assert response_format['schema']['properties']['recommended_next_steps']['items']['type'] == 'string'
    assert len(tracer.spans) == 1
    assert tracer.spans[0].attributes == {
        'frontierops.incident.id': 'INC-2027-001',
        'gen_ai.system': 'azure.ai.foundry',
        'gen_ai.request.model': 'gpt-5.2',
        'frontierops.inference.status': 'completed',
    }


def test_foundry_inference_rejects_unknown_evidence(monkeypatch):
    incident = load_incident('INC-2027-001')
    assert incident is not None
    response_text = json.dumps({
        'summary': 'Investigation summary',
        'findings': [{'statement': 'Unsupported claim.', 'evidence_ids': ['EV-UNKNOWN']}],
        'recommended_next_steps': [],
        'limitations': [],
    })
    _install_foundry_mocks(monkeypatch, response_text, {})
    monkeypatch.setenv('FOUNDRY_OPENAI_ENDPOINT', 'https://example.openai.azure.com')
    monkeypatch.setenv('FOUNDRY_MODEL_DEPLOYMENT', 'gpt-5.2')

    try:
        investigate(incident)
    except ValueError as exc:
        assert str(exc) == 'Foundry response contains invalid evidence references'
    else:
        raise AssertionError('Unknown evidence IDs should be rejected')


def test_foundry_inference_normalizes_statement_objects(monkeypatch):
    incident = load_incident('INC-2027-001')
    assert incident is not None
    evidence_id = incident['evidence'][0]['id']
    response_text = json.dumps({
        'summary': {'statement': 'Investigative summary.', 'evidence_ids': [evidence_id]},
        'findings': [{'statement': 'Observed evidence.', 'evidence_ids': [evidence_id]}],
        'recommended_next_steps': [
            {'statement': 'Review the evidence.', 'evidence_ids': [evidence_id]}
        ],
        'limitations': [{'statement': 'Synthetic evidence only.', 'evidence_ids': [evidence_id]}],
    })
    _install_foundry_mocks(monkeypatch, response_text, {})
    monkeypatch.setenv('FOUNDRY_OPENAI_ENDPOINT', 'https://example.openai.azure.com')
    monkeypatch.setenv('FOUNDRY_MODEL_DEPLOYMENT', 'gpt-5.2')

    report = investigate(incident)

    assert report['summary'] == 'Investigative summary.'
    assert report['recommended_next_steps'] == ['Review the evidence.']
    assert report['limitations'] == ['Synthetic evidence only.']
