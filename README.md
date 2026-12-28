# FrontierOps AI

### Enterprise AI Operations & Incident Response Platform

**Project Owner:** Abiye Owunari  
**Project Type:** Forward Deployed Engineering Portfolio  
**Status:** Dev API and Foundry inference deployed; MVP implementation in progress
**Target Year:** 2027

## Overview

FrontierOps AI is an enterprise agentic AI portfolio project
designed to demonstrate how organizations can accelerate
operational incident investigations using Microsoft Foundry,
Azure, and secure AI engineering practices.

The platform will help operations teams:

- Investigate application and infrastructure incidents.
- Correlate operational telemetry.
- Retrieve troubleshooting knowledge.
- Identify potential contributing factors.
- Generate evidence-grounded investigation reports.
- Recommend actions while maintaining human oversight.

This project uses a fictional financial services organization
and synthetic operational data.

## Current Implementation Status

The dev Azure foundation, GPT-5.2 model deployment, and managed-identity
inference access are deployed. API version 0.3.0 is running in App Service with
Application Insights request and inference tracing; a successful live
Foundry-backed investigation was verified in the `log-fo-dev-abiyedev-appi`
resource. The app is still public and unauthenticated, so it must only be used
with synthetic data until access controls are added.

## Solution Design

The Phase 1 design package documents the business case, customer
requirements, architecture, architecture decisions, and security
design:

- [Business case](docs/business-case.md)
- [Customer requirements](docs/customer-requirements.md)
- [Architecture](docs/architecture.md)
- [Architecture decisions](docs/architecture-decisions.md)
- [Security design](docs/security-design.md)

## Business Problem

Enterprise operations teams frequently investigate incidents
across disconnected monitoring, security, and infrastructure
systems.

This creates challenges including:

- Slow incident investigation.
- Fragmented operational evidence.
- Repetitive troubleshooting.
- Inconsistent incident documentation.
- Limited visibility into operational risk.

FrontierOps AI aims to reduce investigation effort while
maintaining security, governance, and auditability.

## Solution Architecture

The proposed architecture includes:

1. User Interface
   - Lightweight web application
   - Future Copilot Studio integration

2. Application Layer
   - Python
   - FastAPI
   - Docker
   - Azure application hosting

3. AI Orchestration
   - Microsoft Foundry
   - Incident Investigation Agent
   - Infrastructure Diagnostics Agent
   - Knowledge Retrieval Agent
   - Security Governance Agent

4. Enterprise Integrations
   - Azure Monitor
   - Log Analytics
   - Microsoft Sentinel
   - Azure Resource Graph
   - Azure AI Search
   - Azure Blob Storage

5. Security and Governance
   - Microsoft Entra ID
   - Azure RBAC
   - Managed identities
   - Azure Key Vault
   - Audit logging
   - Human approval for remediation

## Initial MVP

The first implementation will support:

- Synthetic incident ingestion.
- Read-only incident investigation.
- Operational evidence retrieval.
- AI-generated incident summaries.
- Knowledge retrieval.
- Evidence-backed recommendations.
- Investigation audit records.

Automated remediation is excluded from the initial release.

## Technology Stack

| Category | Technology |
|---|---|
| Cloud | Microsoft Azure |
| AI | Microsoft Foundry |
| Backend | Python / FastAPI |
| Infrastructure | Terraform |
| CI/CD | Azure DevOps |
| Storage | Azure Blob Storage |
| Search | Azure AI Search |
| Monitoring | Azure Monitor |
| Security | Microsoft Entra ID |
| Containers | Docker |

## Project Structure

frontierops-ai/
├── README.md
├── docs/                 # Business and architecture documentation
├── infrastructure/
│   └── terraform/        # Azure infrastructure
├── src/
│   ├── api/              # FastAPI application
│   ├── agents/           # AI agent implementations
│   ├── integrations/     # Azure service integrations
│   └── security/         # Authorization and governance
├── data/
│   └── synthetic/        # Synthetic incident datasets
├── evaluations/          # AI response quality evaluators and datasets
├── pipelines/            # Azure DevOps pipelines
└── tests/                # Automated tests

## Demonstration Scenarios

### INC-2027-001: Application Performance Degradation

Investigate increased application latency following
an infrastructure deployment.

### INC-2027-002: Suspicious Authentication Activity

Analyze synthetic authentication events and identify
potential security anomalies.

### INC-2027-003: Infrastructure Deployment Failure

Correlate deployment logs and infrastructure telemetry
to identify possible failure causes.

## Success Metrics

The following are initial targets, not achieved results.

| Metric | Target |
|---|---|
| Investigation time reduction | 30% |
| Evidence-grounded answers | >=90% |
| Authorization test pass rate | 100% |
| Deployment success rate | >=95% |
| Critical security findings at release | 0 |
| Successful demonstration scenarios | 3/3 |

## Implementation Roadmap

### Phase 1: Customer Discovery
- Business case
- Requirements
- Architecture
- Success criteria

### Phase 2: Infrastructure
- Dev Terraform foundation and Foundry project deployed
- GPT-5.2 model deployment and inference RBAC deployed in dev
- Web app hosting and API package deployed; CI/CD still next

### Phase 3: Data Integration
- Synthetic incidents
- Monitoring integration
- Knowledge base
- Search configuration

### Phase 4: Agentic AI
- Local incident investigation workflow and evidence-backed reports implemented
- Foundry inference integration implemented and live-tested against INC-2027-001
- Initial INC-2027-001 evaluation suite implemented; deterministic local report meets proposed thresholds
- Live-model evaluation in CI, specialized agents, and additional tool integrations still next

### Phase 5: DevSecOps
- Automated testing
- Security scanning
- Deployment pipelines
- Release approvals

### Phase 6: Governance
- Application Insights request and inference traces deployed and verified in dev
- Authentication (next)
- Authorization
- Audit logging
- Monitoring enhancements
- Threat modeling

### Phase 7: Portfolio Demonstration
- Product walkthrough
- Evaluation results
- Architecture documentation
- Customer-facing case study

## AI response evaluations

The initial evaluation suite covers `INC-2027-001` and checks report JSON
structure, valid evidence references, representation of all four fixture
records, uncertainty around the possible database connection-pool contributor,
unsupported root-cause claims, and unauthorized remediation claims.

Start the API in one PowerShell terminal:

```powershell
python -m uvicorn src.api.main:app --host 127.0.0.1 --port 8000
```

Then run the evaluation in a second terminal:

```powershell
python -m evaluations.run_evaluations
```

To evaluate a different API endpoint, pass `--base-url` or set
`FRONTIEROPS_API_URL`. The runner exits with status 1 if an acceptance
threshold is missed, or status 2 if it cannot retrieve/evaluate the report.
Thresholds are proposed acceptance criteria; evaluation results are reported
separately. The initial local deterministic report passes all thresholds.
Run the same suite against the live Foundry-backed API before treating these
results as evidence of live-model quality. Factuality and safety checks use
dataset-specific text rules; they are regression checks, not a substitute for
human review or semantic verification.

## Security Principles

FrontierOps AI follows these design principles:

1. Least-privilege access.
2. Managed identities where supported.
3. No secrets committed to source control.
4. Read-only investigation by default.
5. Human approval for remediation.
6. Auditable agent and tool activity.
7. Independent authorization enforcement.
8. Synthetic data for public demonstrations.

## Portfolio Objectives

This project demonstrates competencies in:

- Forward Deployed Engineering
- Customer discovery
- Enterprise solution architecture
- Agentic AI engineering
- Cloud infrastructure automation
- Enterprise system integration
- AI security and governance
- CI/CD and DevSecOps
- Business value measurement

## Project Disclaimer

FrontierOps AI is an independent portfolio project.

It is not a Microsoft product or an operational financial
services platform.

All customer scenarios and operational datasets are fictional.

## Author

**Abiye Owunari**

Microsoft Frontier Transformation Engineer

Focus Areas:
- Forward Deployed Engineering
- Enterprise AI Transformation
- Azure Cloud Engineering
- DevOps and Infrastructure Automation
- Cloud Security and Governance
