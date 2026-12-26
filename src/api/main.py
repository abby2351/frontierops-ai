from fastapi import FastAPI, HTTPException
from src.agents.investigation import load_incident, investigate

app = FastAPI(title='FrontierOps AI', version='0.2.0')

@app.get('/health')
def health():
    return {'status':'ok', 'version':app.version}

@app.get('/incidents/{incident_id}')
def incident(incident_id: str):
    result = load_incident(incident_id)
    if result is None:
        raise HTTPException(404, 'Incident not found')
    return result

@app.post('/investigations/{incident_id}')
def investigation(incident_id: str):
    result = load_incident(incident_id)
    if result is None:
        raise HTTPException(404, 'Incident not found')
    try:
        return investigate(result)
    except (ValueError, RuntimeError) as exc:
        raise HTTPException(502, f'Investigation failed: {exc}') from exc
