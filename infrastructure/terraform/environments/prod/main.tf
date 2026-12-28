module "rg" {
  source   = "../../modules/resource_group"
  name     = "rg-${local.prefix}"
  location = var.location
  tags     = local.tags
}

module "storage" {
  source                        = "../../modules/storage"
  name                          = "fo${replace(local.prefix, "-", "")}"
  location                      = var.location
  resource_group_name           = module.rg.name
  public_network_access_enabled = true
  network_default_action        = "Allow"
  tags                          = local.tags
}

module "monitoring" {
  source              = "../../modules/monitoring"
  name                = "log-${local.prefix}"
  location            = var.location
  resource_group_name = module.rg.name
  tags                = local.tags
}

module "vault" {
  source                        = "../../modules/key_vault"
  name                          = "kv-${local.prefix}"
  location                      = var.location
  resource_group_name           = module.rg.name
  public_network_access_enabled = true
  network_default_action        = "Allow"
  tags                          = local.tags
}

module "search" {
  source                        = "../../modules/ai_search"
  name                          = "srch-${local.prefix}"
  location                      = var.location
  resource_group_name           = module.rg.name
  public_network_access_enabled = true
  tags                          = local.tags
}

module "foundry" {
  source                        = "../../modules/foundry"
  name                          = "ai-${local.prefix}"
  project_name                  = "frontierops-incident-investigation-prod"
  project_display_name          = "FrontierOps Incident Investigation Prod"
  model_deployment_name         = "gpt-5.2-prod"
  location                      = var.location
  resource_group_id             = module.rg.id
  public_network_access_enabled = true
  tags                          = local.tags
}

module "identity" {
  source              = "../../modules/identity"
  name                = "id-${local.prefix}"
  location            = var.location
  resource_group_name = module.rg.name
  tags                = local.tags
}

module "hosting" {
  source                        = "../../modules/hosting"
  name                          = "app-${local.prefix}"
  location                      = var.location
  resource_group_name           = module.rg.name
  identity_id                   = module.identity.id
  public_network_access_enabled = true
  app_settings = {
    AZURE_CLIENT_ID                       = module.identity.client_id
    FOUNDRY_OPENAI_ENDPOINT               = module.foundry.openai_endpoint
    FOUNDRY_MODEL_DEPLOYMENT              = module.foundry.model_deployment_name
    APPLICATIONINSIGHTS_CONNECTION_STRING = module.monitoring.app_insights_connection_string
    OTEL_SERVICE_NAME                     = "frontierops-ai-api-prod"
    ENTRA_TENANT_ID                       = var.entra_tenant_id
    ENTRA_API_AUDIENCE                    = var.entra_api_audience
    ENTRA_REQUIRED_SCOPE                  = "access_as_user"
  }
  tags = local.tags
}

resource "azurerm_role_assignment" "storage_reader" {
  scope                            = module.storage.id
  role_definition_name             = "Storage Blob Data Reader"
  principal_id                     = module.identity.principal_id
  principal_type                   = "ServicePrincipal"
  skip_service_principal_aad_check = true
}

resource "azurerm_role_assignment" "foundry_inference" {
  scope                            = module.foundry.id
  role_definition_name             = "Cognitive Services OpenAI User"
  principal_id                     = module.identity.principal_id
  principal_type                   = "ServicePrincipal"
  skip_service_principal_aad_check = true
}
