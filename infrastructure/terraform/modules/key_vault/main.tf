data "azurerm_client_config" "current" {}
resource "azurerm_key_vault" "this" {
  name                          = var.name
  location                      = var.location
  resource_group_name           = var.resource_group_name
  tenant_id                     = data.azurerm_client_config.current.tenant_id
  sku_name                      = "standard"
  rbac_authorization_enabled    = true
  purge_protection_enabled      = true
  public_network_access_enabled = var.public_network_access_enabled
  dynamic "network_acls" {
    for_each = var.network_default_action == null ? [] : [var.network_default_action]
    content {
      bypass         = "AzureServices"
      default_action = network_acls.value
    }
  }
  tags = var.tags
}
