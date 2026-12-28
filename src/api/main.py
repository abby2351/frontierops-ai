import logging
import os

from fastapi import Depends, FastAPI, HTTPException
from opentelemetry import trace
from opentelemetry.trace import Status, StatusCode

from src.agents.investigation import load_incident, investigate
from src.security.entra_auth import require_access_token

app = FastAPI(title='FrontierOps AI', version='0.4.0')
logger = logging.getLogger('frontierops')
tracer = trace.get_tracer(__name__)


def _configure_observability() -> None:
    if not os.getenv('APPLICATIONINSIGHTS_CONNECTION_STRING'):
        return

    from azure.monitor.opentelemetry import configure_azure_monitor
    from opentelemetry.instrumentation.fastapi import FastAPIInstrumentor

    logger.setLevel(logging.INFO)
    configure_azure_monitor(
        logger_name='frontierops',
        instrumentation_options={'fastapi': {'enabled': False}},
    )
    FastAPIInstrumentor.instrument_app(app)
    logger.info(
        'Application Insights telemetry configured',
        extra={'service_name': 'frontierops-ai-api'},
    )


_configure_observability()

@app.get('/health', dependencies=[Depends(require_access_token)])
def health():
    return {'status':'ok', 'version':app.version}

@app.get(
    '/incidents/{incident_id}',
    dependencies=[Depends(require_access_token)],
)
def incident(incident_id: str):
    result = load_incident(incident_id)
    if result is None:
        raise HTTPException(404, 'Incident not found')
    return result

@app.post(
    '/investigations/{incident_id}',
    dependencies=[Depends(require_access_token)],
)
def investigation(incident_id: str):
    result = load_incident(incident_id)
    if result is None:
        raise HTTPException(404, 'Incident not found')
    with tracer.start_as_current_span('frontierops.investigation') as span:
        span.set_attribute('frontierops.incident.id', incident_id)
        try:
            report = investigate(result)
        except (ValueError, RuntimeError) as exc:
            span.set_status(Status(StatusCode.ERROR))
            span.set_attribute('error.type', type(exc).__name__)
            logger.error(
                'Investigation failed',
                extra={'incident_id': incident_id, 'error_type': type(exc).__name__},
            )
            raise HTTPException(502, f'Investigation failed: {exc}') from exc

        mode = report.get('mode')
        findings = report.get('findings')
        span.set_attribute('frontierops.investigation.mode', str(mode))
        if isinstance(findings, list):
            span.set_attribute('frontierops.investigation.finding_count', len(findings))
        logger.info(
            'Investigation completed',
            extra={
                'incident_id': incident_id,
                'mode': mode,
                'finding_count': len(findings) if isinstance(findings, list) else 0,
            },
        )
        return report
