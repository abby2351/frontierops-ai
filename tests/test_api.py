from fastapi.testclient import TestClient
from src.api.main import app
client=TestClient(app)
def test_health(): assert client.get('/health').json()['status']=='ok'
def test_missing(): assert client.get('/incidents/unknown').status_code==404
def test_investigation(monkeypatch):
    monkeypatch.delenv('FOUNDRY_PROJECT_ENDPOINT',raising=False)
    monkeypatch.delenv('FOUNDRY_MODEL_DEPLOYMENT',raising=False)
    response=client.post('/investigations/INC-2027-001')
    assert response.status_code==200
    report=response.json()
    assert report['mode']=='local-deterministic'
    assert all(f['evidence_ids'] for f in report['findings'])
