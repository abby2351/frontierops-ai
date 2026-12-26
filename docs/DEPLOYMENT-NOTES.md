# Deployment notes and caveats

- The dev Terraform infrastructure and API package are deployed; the production-like environment and CI/CD pipeline are not yet deployed.
- Azure AI/Foundry and Search availability, quotas, names, and SKU pricing depend on region and subscription. Adjust `location` and model selection after verification.
- The dev Foundry account, project, and pinned `gpt-5.2` (`2025-12-11`) Global Standard deployment are deployed. Azure reports model provisioning state `Succeeded`. The web app has the account OpenAI v1 endpoint and deployment settings; its user-assigned identity has the `Cognitive Services OpenAI User` role. API v0.2.0 is deployed; health and a live Foundry investigation for `INC-2027-001` returned HTTP 200.
- `gpt-4.1-mini` deployment SKUs were rejected in Canada Central; `gpt-5.2` Global Standard is the deployed regional option.
- App Service runs `python -m uvicorn src.api.main:app --host 0.0.0.0 --port 8000`; zip deployment installs `requirements.txt` through Oryx. Add a CI/CD deployment pipeline.
- The web app has a public endpoint and no user authentication in this scaffold. **Do not expose it with real data**; configure Entra authentication, networking restrictions and authorization before public deployment.
- Key Vault purge protection prevents immediate full deletion; plan for resource cleanup.
- Configure Azure Storage remote backend and state locking for each environment before team use.
- Foundry inference uses the account Azure OpenAI v1 endpoint (`https://<account>.openai.azure.com/openai/v1/`), Entra ID token scope `https://ai.azure.com/.default`, and the app's user-assigned managed identity. Set `FOUNDRY_OPENAI_ENDPOINT` and `FOUNDRY_MODEL_DEPLOYMENT` together; with neither set, the API returns a deterministic local report. A schema-constrained live GPT-5.2 response and evidence references were verified through the deployed API.
