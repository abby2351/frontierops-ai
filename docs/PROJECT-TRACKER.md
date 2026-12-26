# FrontierOps AI delivery tracker

Statuses: **Done** = artifact exists and validated; **Scaffolded** = implementation provided but deployment not verified; **Next** = not yet implemented.

| ID | Deliverable | Status | Acceptance criterion |
|---|---|---|---|
| 3.1 | Resource group module | Scaffolded | `terraform plan` succeeds in dev |
| 3.2 | Storage module | Scaffolded | Storage account and private container provisioned |
| 3.3 | Log Analytics | Scaffolded | Workspace provisioned |
| 3.4 | Application Insights | Scaffolded | Workspace-backed component provisioned |
| 3.5 | Key Vault | Scaffolded | RBAC-enabled vault provisioned |
| 3.6 | AI Search | Scaffolded | Search service provisioned |
| 3.7 | Foundry account | Scaffolded | Account provisioned; project and model deployment still Next |
| 3.8 | Managed identity and RBAC | Scaffolded | Identity assigned to app; storage reader role verified |
| 3.9 | App hosting | Scaffolded | Linux App Service plan and web app provisioned; package deployment Next |
| 3.10 | Dev and production-like environments | Scaffolded | Independent plans, state, and deployment validation |
| 4.1 | Incident ID API | Done (code) | GET synthetic incident by ID |
| 4.2 | Synthetic incident evidence | Done (code) | Fixture includes deployment, metrics, diagnostics |
| 4.3 | Foundry reasoning adapter | Scaffolded | Live model returns valid JSON report |
| 4.4 | Evidence-backed report | Done (local code) | Findings cite evidence IDs |
| 4.5 | Tests | Done (code) | Tests pass in target environment |
| 4.6 | Azure storage/monitor integration | Next | Read-only identity-based data access |
| 5.1 | Azure DevOps IaC pipeline | Next | Validate, plan, approval, apply |
| 5.2 | Application pipeline | Next | Test, build, deploy, smoke test |
| 5.3 | AI evaluation pipeline | Next | Grounding, correctness, policy checks |

## Immediate next actions
1. Run `terraform fmt`, `init`, `validate`, `plan` against dev and correct provider/version or regional issues.
2. Configure secured remote state and Azure DevOps workload identity federation before any team deployment.
3. Deploy dev foundation; verify identity, RBAC, quotas, Foundry availability and costs.
4. Provision Foundry project and model deployment, then set endpoint and model settings.
5. Run the API locally; test `INC-2027-001` with and without Foundry.
6. Package and deploy the API, configure Entra authentication and private access.
7. Repeat controlled deployment to production-like environment.

## Decision log
- Initial MVP is read-only, no remediation execution.
- Dev and prod are separate Terraform roots; prod means demonstration environment, not actual production readiness.
- Application uses synthetic JSON fixtures before live telemetry integration.
- Foundry model and project deployment intentionally not hard-coded because regional availability and quota must be checked.
