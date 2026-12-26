# FrontierOps AI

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
