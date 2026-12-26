resource "azurerm_service_plan" "this" {
  name                = "${var.name}-plan"
  resource_group_name = var.resource_group_name
  location            = var.location
  os_type             = "Linux"
  sku_name            = "B1"
  tags                = var.tags
}
resource "azurerm_linux_web_app" "this" {
  name                = var.name
  resource_group_name = var.resource_group_name
  location            = var.location
  service_plan_id     = azurerm_service_plan.this.id
  https_only          = true
  identity {
    type         = "UserAssigned"
    identity_ids = [var.identity_id]
  }
  site_config {
    always_on = true
    application_stack {
      python_version = "3.11"
    }
  }
  app_settings = {
    SCM_DO_BUILD_DURING_DEPLOYMENT = "true"
  }
  tags = var.tags
}
