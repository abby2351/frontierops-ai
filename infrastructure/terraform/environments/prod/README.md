# Production-like Terraform environment

This root uses a separate Azure Storage backend from development. Its backend
configuration is in `versions.tf`; the existing production resource group was
imported into this state. A production apply was attempted and failed while
creating the workload role assignments, so resources may already be partially
provisioned. Always generate and review a fresh plan against the current
production state before applying. The development infrastructure pipeline
remains scoped to `environments/dev`.

The root requires these inputs:

| Variable | Value or source |
|---|---|
| `subscription_id` | `f1f2c46e-1d94-4e5b-8bb3-aa9f5b7ef140` |
| `entra_tenant_id` | `f6926eb5-201a-479b-b200-f243c4e8420f` |
| `entra_api_audience` | Client ID for the `FrontierOps AI API Prod` app registration |
| `suffix` | Globally unique lowercase letters/numbers, 4-8 characters |

Supply IDs through Terraform variables or `TF_VAR_` environment variables;
they are identifiers, not credentials. The app registration exposes the
delegated `access_as_user` scope. The API validates the tenant, client-ID
audience, and scope. No client secret is needed by the API or test client.

The production-like API is wired to its own Application Insights connection
string and uses service name `frontierops-ai-api-prod`. The Foundry model
deployment is named `gpt-5.2-prod`.

## Networking posture

Public network access is explicitly enabled for the App Service, Foundry,
Azure AI Search, Storage, and Key Vault. Storage and Key Vault network ACL
default actions are explicitly `Allow`, preserving reachability while private
endpoints, VNet integration, routing, and DNS are not yet configured. This is
not a production-hardened network boundary: the services remain reachable
through their public endpoints. Local authentication is disabled for Foundry
and AI Search; Storage uses OAuth/RBAC settings, and Key Vault uses RBAC.

Before restricting public access, design and validate the App Service VNet
integration, private endpoints, private DNS zones, and required service
connectivity.

## Pipeline RBAC

The production pipeline service principal needs `Contributor` on the
production resource group and `Storage Blob Data Contributor` on only the
production Terraform state container. Creating the workload's two role
assignments also requires `Role Based Access Control Administrator` at the
Storage account and Foundry account scopes. Use Azure role-assignment
conditions to restrict those grants to the production workload managed
identity and only the `Storage Blob Data Reader` and `Cognitive Services
OpenAI User` roles; do not grant role-assignment permissions at subscription
scope. Terraform explicitly sends `principal_type = "ServicePrincipal"` for
both assignments so the constrained authorization condition can match the
request.

The production destroy pipeline service principal also needs a separate custom
role assignment at subscription scope with only the action
`Microsoft.Resources/subscriptions/resourceGroups/read`. The resource-group
scoped `Contributor` grant disappears during asynchronous group deletion, but
Terraform still needs this read action to poll until deletion completes. This
permission is metadata-read-only and does not grant resource access,
create/delete operations, or role-assignment permissions. See the repository
README's destroy pipeline RBAC section for the custom role setup and equivalent
dev requirement.
