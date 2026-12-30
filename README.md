# FrontierOps AI

### Enterprise AI Operations & Incident Response Platform

**Project Owner:** Abiye Owunari  
**Project Type:** Forward Deployed Engineering Portfolio  
**Status:** Dev API, Foundry inference, observability, and Entra token enforcement deployed; MVP implementation in progress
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

The dev Azure foundation, GPT-5.2 model deployment, managed-identity inference
access, Application Insights tracing, and Microsoft Entra delegated-token
validation are deployed with API version 0.4.0. Anonymous API requests return
HTTP 401; a live delegated request still requires client consent to the API scope.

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
├── scripts/              # Deployment and API smoke-test utilities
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
- Application CI/CD YAML validates dependencies, tests, deterministic AI
  evaluations, packages, and defines guarded dev deployment and smoke/live
  evaluation gates; Azure DevOps registration is still required
- Infrastructure pipeline and security scanning
- Release approvals

### Phase 6: Governance
- Application Insights request and inference traces deployed and verified in dev
- Microsoft Entra delegated authentication and authorization deployed in dev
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
For protected API instances, set `FRONTIEROPS_API_TOKEN` to a valid delegated
bearer token; the runner sends it as an Authorization header and does not print
or persist it.
Thresholds are proposed acceptance criteria; evaluation results are reported
separately. The initial local deterministic report passes all thresholds.
Run the same suite against the live Foundry-backed API before treating these
results as evidence of live-model quality. Factuality and safety checks use
dataset-specific text rules; they are regression checks, not a substitute for
human review or semantic verification.

## Azure DevOps application pipeline

The application pipeline is defined in
[`pipelines/azure-pipelines-app.yml`](pipelines/azure-pipelines-app.yml). It
tests pull requests and `main`, runs deterministic evaluations, and packages
the app with its production dependencies in App Service's
`.python_packages/lib/site-packages` layout. Successful `main` builds can
deploy to the existing `app-fo-dev-abiyedev` App Service, verify anonymous
requests are denied and authenticated requests succeed, then run/publish live
Foundry evaluation results. The deployment uses zip deploy and leaves
Terraform-managed App Service settings untouched.

Before queueing it in Azure DevOps:

1. Create a pipeline using `pipelines/azure-pipelines-app.yml`.
2. Provide an Azure Resource Manager service connection named
   `FrontierOps-Dev-ARM` (or update `azureServiceConnection` in the YAML) with
   deployment rights scoped to the dev resource group.
3. Create/authorize the `frontierops-dev` environment and configure any desired
   deployment approvals/checks.
4. Add `FRONTIEROPS_API_TOKEN` as a secret pipeline variable containing a
   delegated token for the API's `access_as_user` scope. The token must have
   valid user/admin consent and remain unexpired through pre-deploy smoke,
   post-deploy smoke, and live evaluation.

The pre-deploy authenticated smoke check intentionally blocks rollout if the
secret is missing/expired or the current deployment is unhealthy. A static
delegated token expires and is not a sustainable unattended credential; use a
supported application-permission/client-credentials design (with corresponding
API authorization support) or another approved fresh-token acquisition flow
before relying on scheduled unattended live evaluations.
The supplied Azure DevOps run `20261228.1` completed its live evaluation task
successfully. The result JSON was not available here, so inspect its published
artifact before concluding that every evaluation threshold passed; a green task
status alone is not a substitute for checking the report metrics.

The application pipeline also contains a production-like release stage after
the successful dev deployment. Before enabling it, authorize
`FrontierOps-Prod-ARM` only for this pipeline with deployment rights scoped to
`rg-fo-prod-abiyedev`, create/authorize the `frontierops-prod` environment, and
configure its independent approval/check policies. The stage also pauses for
manual validation before deployment. Create and authorize a
`frontierops-prod-secrets` variable group containing
`FRONTIEROPS_PROD_API_TOKEN` as a secret: it must be a fresh, consented
delegated token for
`api://eaad0737-ed90-456d-81b2-6c6d3774dbbb/access_as_user`. Do not reuse the
development token or place tokens in source control. The stage checks the
production subscription and App Service, deploys the same tested package,
confirms the production Entra audience, `gpt-5.2-prod` Foundry endpoint/model,
and Application Insights setting remain configured, verifies anonymous
requests are denied and authenticated requests succeed, then runs the live
evidence-grounded evaluation and publishes its JSON artifact. ZIP deployment
does not run Terraform or modify Terraform state. A successful YAML change
alone does not deploy the app: the Azure DevOps prerequisites, approval, valid
production token, and successful live evaluation are still required.

## Azure DevOps Terraform infrastructure pipeline

The infrastructure pipeline is defined in
[`pipelines/azure-pipelines-infra.yml`](pipelines/azure-pipelines-infra.yml).
Pull requests run formatting, validation, and Checkov scans without Azure
credentials. Successful `main` runs create separate dev and production plan
stages, each bound to its own Terraform root, remote state, service connection,
and artifact. Both plans block resource deletion/replacement and require
human review before their respective apply stages. The production plan stage
runs independently of the dev apply stage, so a failed dev deployment does not
hide production planning. Production apply also targets the
`frontierops-prod` Azure DevOps environment and verifies the production
resource group and App Service afterward. Immediately before apply, the
pipeline refreshes state and creates a current plan. It applies only when every
pending resource and output change exactly matches the approved plan; reviewed
changes that have already become no-ops are safely omitted. If a pending change
is new or differs, it stops for a new plan review, and if state already matches,
it skips apply. This avoids applying stale plans or unreviewed changes. Checkov
reports the full Terraform scan and blocks changes that fail the explicitly
selected HTTPS/TLS, private blob access, managed identity, and Key Vault
recovery controls; its current local checks do not provide severity metadata
for a reliable severity-only gate. The current full scan reports 27 findings
while the 13 selected blocking controls pass; triage the advisory findings
before production-like deployment.

Terraform plan and apply operations wait up to 20 minutes for the backend
state lock to clear, allowing another active pipeline operation to finish.
Main-branch CI runs are batched so pushes do not start concurrent copies of the
infrastructure pipeline. The pipeline does not disable locking or automatically
force-unlock state. If lock acquisition still times out, check for another
running pipeline using the same environment state; only consider a manual
unlock after confirming the owning Terraform operation has ended and the lock
is stale.

### Manually gated Terraform destroy and rebuild

[`pipelines/azure-pipelines-destroy.yml`](pipelines/azure-pipelines-destroy.yml)
is a separate, manually queued workflow with no CI or PR trigger. Queue it with
`targetEnvironment` set to `dev`, `prod`, or `both`, and type the exact
confirmation `DESTROY`. `both` destroys dev first and proceeds to a separately
reviewed production apply only after dev teardown succeeds; production-only
requests do not depend on or wait for the dev stages. Both destroy plans are
generated before either environment is changed. Each environment
publishes a destroy plan for review, requires manual validation, and uses its
existing Azure DevOps deployment environment (including configured approval
checks) before applying. After approval, the apply stage creates a fresh
destroy plan and proceeds only when its pending deletes exactly match the
reviewed plan; it rejects creates, updates, replacements, and an existing
resource group not included for deletion.
If a previous attempt already deleted the Azure resources but failed while
polling the resource group, a fresh plan may contain no pending deletions. The
approved apply still applies that refreshed plan so Terraform can persist the
provider's refreshed state instead of exiting with stale objects in the remote
state.

This deletes the selected resource group and **everything in it**, including
resources not tracked by Terraform. The normal infrastructure pipeline keeps
AzureRM's non-empty resource group deletion safeguard enabled. Only the
confirmed destroy plan/apply sets
`prevent_resource_group_deletion_if_not_empty=false`, allowing Azure's
resource-group delete API to remove orphaned nested resources such as
Application Insights smart-detection rules. Because Key Vault purge protection
is enabled, the vault is soft-deleted and remains recoverable until Azure
permits purge; this workflow does not bypass that protection. The separate
Terraform state Storage account/container is outside those resource groups and
is not deleted, so the normal infrastructure pipeline can recreate resources later.
Configure an Azure DevOps **Exclusive lock** check on both `frontierops-dev` and
`frontierops-prod` to prevent apply-versus-destroy overlap across pipelines.
Never use `-lock=false`; stale backend leases must be investigated and cleared
only after their owner is confirmed inactive. Restrict destroy pipeline queue
permissions and plan artifact access to authorized operators; plans may contain
sensitive values. Create a separate Azure DevOps pipeline for this YAML, limit
its queue permissions, and authorize both existing service connections and
deployment environments for it. After infrastructure is rebuilt, use the
application pipeline to redeploy and validate the API packages.

Before a destroy run, the dev and production pipeline identities also need
permission to remove only their workload's Storage Blob Data Reader and
Cognitive Services OpenAI User assignments. Grant conditional `Role Based
Access Control Administrator` at the matching environment's Storage and
Foundry account scopes, with the condition restricted to those two role IDs
and that environment's current managed-identity principal ID. The Terraform
role assignments explicitly set `principal_type = "ServicePrincipal"` to
match that condition. Key Vault soft-delete inspection separately requires
`Microsoft.KeyVault/locations/deletedVaults/read`; the pipeline identities
have a custom role containing only that action because it is evaluated at
subscription scope. It grants no vault-data access and no purge permission.
They also need a separate custom role named `FrontierOps Resource Group
Deletion Reader`, assigned at subscription scope, with only the action
`Microsoft.Resources/subscriptions/resourceGroups/read`. The destroy
pipeline's `Contributor` grant is scoped to the resource group; Azure removes
that scope as asynchronous deletion proceeds, while Terraform still needs to
read the resource group to confirm deletion. This narrow subscription-level
grant allows only resource-group metadata reads; it does not grant resource
access, create/delete operations, or role-assignment permissions. Create the
role definition with only that action and the current subscription in
`AssignableScopes`, then assign it at subscription scope to each dev/prod
pipeline service principal that may run destroy. After a final teardown,
revoke the subscription-scoped read-only role assignments if the destroy
pipelines no longer need them; the custom role definitions themselves grant
nothing without assignments. A rebuild creates new managed-identity principal
IDs, so refresh the conditional role-assignment permissions before the next
destroy run. Allow Azure RBAC time to propagate, then queue a new destroy run
so it creates and reviews a fresh plan after any partial teardown.

Before creating the Azure DevOps pipeline:

1. Install the Microsoft DevLabs Terraform task extension so
   `TerraformInstaller@1` is available.
2. Create a pipeline using `pipelines/azure-pipelines-infra.yml`.
3. Authorize `FrontierOps-Dev-ARM` and `FrontierOps-Prod-ARM` only for this
   pipeline. Dev uses the existing `tfstate` container in
   `stfrontieropstf366178`; prod uses the isolated `tfstate` container in
   `stfotfstateprodabiyedev`. Each service principal needs
   `Storage Blob Data Contributor` on its own container; the pipeline checks
   access before Terraform initialization and fails closed on unexpected
   subscription or tenant IDs. The production principal also needs
   `Contributor` on the production resource group and conditionally scoped
   `Role Based Access Control Administrator` on the production Storage and
   Foundry accounts, limited to assigning the two workload roles to the
   production managed identity. Do not grant this permission at subscription
   scope.
4. Ensure `frontierops-dev` and `frontierops-prod` are authorized for the
   pipeline. Each apply has a manual validation step and a deployment job
   bound to its environment. Configure environment approval/check policies
   with the intended independent approvers before production apply.
5. Restrict pipeline artifact/read permissions and retention. Saved plans and
   human-readable plan files can contain sensitive Terraform values.

The dev and production roots use distinct remote state. The production resource
group is imported into the production state. A production apply was attempted
and failed while creating the workload role assignments, so production
resources may be partially provisioned. Generate and review a fresh plan
against the current state before the next approved apply; do not reuse any
previous saved plan. The Azure DevOps service principal
`owunaria-FrontierOps-3a3b5082-dfb1-4364-a95f-e9cec3e5925a` has been granted
the minimum blob data role on the existing dev state container to resolve the
backend access denial.

## Microsoft Entra API authentication

The API requires a Microsoft Entra v2 delegated access token carrying the
`access_as_user` scope. The health, incident, and investigation endpoints are
all protected. Tokens are signature-validated against the tenant's OpenID
signing keys, then checked for issuer, audience, tenant, expiry, and scope.
Authentication fails closed if the tenant or API audience is not configured.
The API does not use or log bearer tokens.

The dev API registration is single-tenant and exposes this scope:

```text
api://df8b6c1c-1210-4832-9914-1d048050b041/access_as_user
```

For an interactive developer session, sign in with the API scope (the user may
need to grant consent, or a tenant administrator may need to grant admin
consent), then obtain a token:

```powershell
az login --scope api://df8b6c1c-1210-4832-9914-1d048050b041/access_as_user
$token = az account get-access-token --scope api://df8b6c1c-1210-4832-9914-1d048050b041/access_as_user --query accessToken -o tsv
Invoke-RestMethod -Uri "https://app-fo-dev-abiyedev.azurewebsites.net/health" -Headers @{ Authorization = "Bearer $token" }
```

For the local API and evaluation runner, configure the same tenant and audience
values and provide the token only in the current PowerShell session:

```powershell
$env:ENTRA_TENANT_ID = "<your-tenant-id>"
$env:ENTRA_API_AUDIENCE = "<your-api-application-id>"
$env:FRONTIEROPS_API_TOKEN = az account get-access-token --scope api://<your-api-application-id>/access_as_user --query accessToken -o tsv
```

Terraform's dev root requires `entra_tenant_id` and `entra_api_audience`
(the API registration's application/client ID) when planning or applying.
Do not disable token validation for deployed environments. The API registration
is a tenant-level resource and is currently managed outside Terraform; track
its scope and consent configuration alongside the environment. A delegated
token cannot be obtained until the client receives user or administrator
consent for this scope.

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
