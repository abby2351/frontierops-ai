resource "azurerm_log_analytics_workspace" "this" {
  name                = var.name
  location            = var.location
  resource_group_name = var.resource_group_name
  sku                 = "PerGB2018"
  daily_quota_gb      = 1
  retention_in_days   = 30
  tags                = var.tags
}
resource "azurerm_application_insights" "this" {
  name                 = "${var.name}-appi"
  location             = var.location
  resource_group_name  = var.resource_group_name
  daily_data_cap_in_gb = 1
  application_type     = "web"
  workspace_id         = azurerm_log_analytics_workspace.this.id
  tags                 = var.tags
}
