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
| 3.9 | App hosting | Deployed (dev); API v0.4.0 running | Keep hosting and API authentication settings aligned |
| 3.10 | Dev and production-like environments | Dev deployed; prod configured | Validate production plan and deploy only after dev verification |
| 4.1 | Incident ID API | Done (code) | GET synthetic incident by ID |
| 4.2 | Synthetic incident evidence | Done (code) | Fixture includes deployment, metrics, diagnostics |
| 4.3 | Foundry reasoning adapter | Live-tested in dev | GPT-5.2 returns valid JSON from the deployed API |
| 4.4 | Evidence-backed report | Done (local and live) | Findings cite evidence IDs |
| 4.5 | Tests and AI evaluation | Deterministic suite passed; live Foundry task completed in pipeline, result JSON not inspected here | Verify published live result thresholds and cover remaining scenarios |
| 4.6 | Application Insights observability | Deployed and verified (dev) | Successful investigation request, custom spans, and Foundry dependency appear in App Insights |
| 4.7 | Azure storage/monitor data integration | Next | Read-only identity-based data access |
| 4.8 | Microsoft Entra API authentication | Deployed (dev); anonymous access denied | Verify a delegated token after user/admin consent to `access_as_user` |
| 5.1 | Azure DevOps IaC pipeline | YAML implemented; Azure DevOps setup/run pending | Validate, plan existing dev state, approval, apply, verify |
| 5.2 | Application pipeline | First automated dev deployment and live Foundry task succeeded (run 20261228.1) | Confirm published live-evaluation JSON thresholds |
| 5.3 | AI evaluation pipeline | Deterministic and live gates executed; result JSON review pending | Confirm all published quality metrics pass |

## Immediate next actions
1. Complete consent and verify the deployed API with a real delegated token.
2. Review the successful application run's published live-evaluation JSON and confirm every threshold.
3. Configure and run the Terraform pipeline using the existing service connection, dev state backend, and approval controls.
4. Replace the expiring delegated-token secret with a sustainable unattended authentication flow before scheduled live evaluations.
5. Add Azure Storage/Monitor read-only integrations and their authorization tests.
6. Configure a separate remote backend and approval process before any production-like Terraform plan/apply.

## Decision log
- Initial MVP is read-only, no remediation execution.
- Dev and prod are separate Terraform roots; prod means demonstration environment, not actual production readiness.
- Application uses synthetic JSON fixtures before live telemetry integration.
- Dev uses pinned `gpt-5.2` version `2025-12-11` with Global Standard capacity 10; the deployment and app identity's inference role were applied successfully in Canada Central.
- The initial `INC-2027-001` evaluation suite is implemented in `evaluations/`; its deterministic local report meets all proposed thresholds. Live-model evaluation remains to be run and wired into CI.
- API v0.3.0 configures Azure Monitor OpenTelemetry from the Terraform-managed Application Insights connection string. A live Foundry investigation produced a successful HTTP request span, correlated investigation/inference spans, and a successful OpenAI v1 dependency in `log-fo-dev-abiyedev-appi`; telemetry includes incident ID, mode, model, and finding count, not prompt or report contents.
- API v0.4.0 and Terraform now enforce Microsoft Entra v2 delegated access tokens with the `access_as_user` scope on health, incident, and investigation routes. Unauthenticated health and incident requests returned 401. Signature/issuer/audience/tenant/scope validation and authenticated route behavior pass local tests. A real user token has not yet been obtained because the Azure CLI client has not received delegated consent; complete consent before marking live authenticated access verified.
- The application pipeline completed its first automated dev deployment and live Foundry evaluation task successfully (Azure DevOps run `20261228.1`, per the supplied screenshot). The published result JSON was not available in this repository/session, so all quality thresholds still require artifact inspection.
- The Terraform infrastructure pipeline YAML validates both roots, scans with Checkov, plans against only the existing dev remote state, rejects resource deletions/replacements, requires manual approval, applies the saved plan, and verifies the dev resource group/App Service. Azure DevOps registration and an actual infrastructure pipeline run remain outstanding; the prod root has no remote backend and is intentionally excluded from apply.
- Current Checkov scan baseline: 27 advisory findings have no severity metadata; the pipeline's 13 selected blocking security controls pass. Review the full findings before production-like deployment.
