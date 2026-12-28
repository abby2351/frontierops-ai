resource "azurerm_service_plan" "this" {
  name                = "${var.name}-plan"
  resource_group_name = var.resource_group_name
  location            = var.location
  os_type             = "Linux"
  sku_name            = "B1"
  tags                = var.tags
}
resource "azurerm_linux_web_app" "this" {
  name                                           = var.name
  resource_group_name                            = var.resource_group_name
  location                                       = var.location
  service_plan_id                                = azurerm_service_plan.this.id
  https_only                                     = true
  public_network_access_enabled                  = var.public_network_access_enabled
  ftp_publish_basic_authentication_enabled       = false
  webdeploy_publish_basic_authentication_enabled = false
  identity {
    type         = "UserAssigned"
    identity_ids = [var.identity_id]
  }
  site_config {
    always_on        = true
    app_command_line = "python -m uvicorn src.api.main:app --host 0.0.0.0 --port 8000"
    application_stack {
      python_version = "3.11"
    }
  }
  app_settings = merge(
    { SCM_DO_BUILD_DURING_DEPLOYMENT = "true" },
    var.app_settings
  )
  tags = var.tags
}
