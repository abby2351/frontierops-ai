# Deployment notes and caveats

- The Terraform code is a starting scaffold, not a validated Azure deployment. Check provider compatibility using `terraform init` and `terraform validate`.
- Azure AI/Foundry and Search availability, quotas, names, and SKU pricing depend on region and subscription. Adjust `location` and model selection after verification.
- The Foundry account is created without a project or model deployment. Set those up before testing live inference.
- App Service is provisioned but no application artifact is deployed. Add a deployment pipeline and startup command (`python -m uvicorn src.api.main:app --host 0.0.0.0 --port 8000`) with dependencies installed.
- The web app has a public endpoint and no user authentication in this scaffold. **Do not expose it with real data**; configure Entra authentication, networking restrictions and authorization before public deployment.
- Key Vault purge protection prevents immediate full deletion; plan for resource cleanup.
- Configure Azure Storage remote backend and state locking for each environment before team use.
- Foundry code uses a token provider passed as the OpenAI `api_key` callable, as in current Python client patterns; verify installed SDK versions and authentication scope with your Foundry endpoint.
