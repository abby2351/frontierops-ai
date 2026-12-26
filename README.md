# FrontierOps AI

<<<<<<< HEAD
Enterprise AI Operations and Incident Response portfolio project by Abiye Owunari.

> Status: implementation scaffold, **not deployed**. Fictional financial-services customer and synthetic evidence only.

## Scope
- Step 3: reusable Terraform foundation for `dev` and `prod` (production-like).
- Step 4: read-only FastAPI incident investigation for `INC-2027-001`.
- Optional Foundry inference requires a deployed model and credentials. Local deterministic mode runs without Azure.

## Architecture
Analyst -> FastAPI -> incident/evidence repository -> investigation engine -> evidence-backed report.
Foundry Responses API is an optional reasoning layer; authorization and evidence selection stay in application code.
Azure foundation: resource group, storage, Log Analytics, Application Insights, Key Vault, AI Search, Foundry account, user-assigned identity, RBAC, Linux App Service.

## Local quick start
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# Linux/macOS: source .venv/bin/activate
python -m pip install -r requirements.txt
python -m uvicorn src.api.main:app --reload
# GET http://127.0.0.1:8000/health
# GET http://127.0.0.1:8000/incidents/INC-2027-001
# POST http://127.0.0.1:8000/investigations/INC-2027-001
```
Set `FOUNDRY_PROJECT_ENDPOINT` and `FOUNDRY_MODEL_DEPLOYMENT` to enable the Foundry-backed response. Otherwise the API returns a deterministic evidence summary, explicitly marked as local mode.

## Terraform quick start
```bash
az login
az account set --subscription YOUR_SUBSCRIPTION_ID
cd infrastructure/terraform/environments/dev
terraform init
terraform plan -var='subscription_id=YOUR_SUBSCRIPTION_ID' -var='suffix=YOUR_UNIQUE_SUFFIX'
# review plan and Azure costs before applying:
terraform apply -var='subscription_id=YOUR_SUBSCRIPTION_ID' -var='suffix=YOUR_UNIQUE_SUFFIX'
```
For the production-like environment use `environments/prod`. Use distinct suffixes, subscription-scoped permissions and separate remote state. **This scaffold uses local state until a secure backend is configured; never commit state.** Foundry project/model deployment is a follow-on task; the Terraform foundation provisions the account only.

## Validation
```bash
python -m pip install -r requirements-dev.txt
python -m pytest -q
terraform fmt -recursive -check infrastructure/terraform
```

## Tracking
See [docs/PROJECT-TRACKER.md](docs/PROJECT-TRACKER.md) for current status, blockers, acceptance criteria, and next tasks.

## Safety
Synthetic data only; read-only investigation; no remediation tools. Deployments incur Azure costs. Apply least privilege, secure remote Terraform state, private networking and authentication before exposing the API publicly.

## References
- https://learn.microsoft.com/en-us/azure/foundry/how-to/create-resource-terraform
- https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/responses-api
=======
### Enterprise AI Operations & Incident Response Platform

**Project Owner:** Abiye Owunari  
**Project Type:** Forward Deployed Engineering Portfolio  
**Status:** Planning and Architecture  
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
├── evaluations/          # AI evaluation framework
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
- Terraform modules
- Azure resources
- Identity and access controls
- CI/CD foundation

### Phase 3: Data Integration
- Synthetic incidents
- Monitoring integration
- Knowledge base
- Search configuration

### Phase 4: Agentic AI
- Investigation workflow
- Specialized agents
- Tool integrations
- AI evaluation

### Phase 5: DevSecOps
- Automated testing
- Security scanning
- Deployment pipelines
- Release approvals

### Phase 6: Governance
- Authentication
- Authorization
- Audit logging
- Monitoring
- Threat modeling

### Phase 7: Portfolio Demonstration
- Product walkthrough
- Evaluation results
- Architecture documentation
- Customer-facing case study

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
>>>>>>> 2aae454476fc6818a9f28cc1da3cd14fa0faec49
