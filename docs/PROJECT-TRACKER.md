# FrontierOps AI delivery tracker

Statuses: **Deployed (dev)** = confirmed in the dev Terraform state/Azure inventory; **Configured** = code is ready but not applied; **Next** = not yet implemented.

| ID | Deliverable | Status | Acceptance criterion |
|---|---|---|---|
| 3.1 | Resource group module | Deployed (dev) | Resource group exists in Azure and Terraform state |
| 3.2 | Storage module | Deployed (dev) | Storage account and incident container are tracked |
| 3.3 | Log Analytics | Deployed (dev) | Workspace exists in Azure and Terraform state |
| 3.4 | Application Insights | Deployed (dev) | Workspace-backed component exists in Azure |
| 3.5 | Key Vault | Deployed (dev) | RBAC-enabled vault exists in Azure |
| 3.6 | AI Search | Deployed (dev) | Search service exists in Azure |
| 3.7 | Foundry account, project, and model | Deployed (dev) | Account, project, and GPT-5.2 Global Standard deployment report Succeeded |
| 3.8 | Managed identity and RBAC | Deployed (dev) | App identity has `Cognitive Services OpenAI User` and `Storage Blob Data Reader` |
| 3.9 | App hosting | Deployed (dev); API v0.2.0 running | Configure authentication/access restrictions before real data |
| 3.10 | Dev and production-like environments | Dev deployed; prod configured | Validate production plan and deploy only after dev verification |
| 4.1 | Incident ID API | Done (code) | GET synthetic incident by ID |
| 4.2 | Synthetic incident evidence | Done (code) | Fixture includes deployment, metrics, diagnostics |
| 4.3 | Foundry reasoning adapter | Live-tested in dev | GPT-5.2 returns valid JSON from the deployed API |
| 4.4 | Evidence-backed report | Done (local and live) | Findings cite evidence IDs |
| 4.5 | Tests | Passed (local and mocked inference) | Add AI evaluation coverage and live-model smoke tests |
| 4.6 | Azure storage/monitor integration | Next | Read-only identity-based data access |
| 5.1 | Azure DevOps IaC pipeline | Next | Validate, plan, approval, apply |
| 5.2 | Application pipeline | Next | Test, build, deploy, smoke test |
| 5.3 | AI evaluation pipeline | Next | Grounding, correctness, policy checks |

## Immediate next actions
1. Configure Entra authentication and restrict public access before using non-synthetic data.
2. Add Azure Storage/Monitor read-only integrations and their authorization tests.
3. Configure Azure DevOps workload identity federation and CI/CD pipelines before team deployments.
4. Add AI evaluation coverage and test the remaining demonstration scenarios.
5. Validate and deploy the production-like environment after dev verification.

## Decision log
- Initial MVP is read-only, no remediation execution.
- Dev and prod are separate Terraform roots; prod means demonstration environment, not actual production readiness.
- Application uses synthetic JSON fixtures before live telemetry integration.
- Dev uses pinned `gpt-5.2` version `2025-12-11` with Global Standard capacity 10; the deployment and app identity's inference role were applied successfully in Canada Central.
