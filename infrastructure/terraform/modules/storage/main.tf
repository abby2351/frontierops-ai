resource "azurerm_storage_account" "this" {
  name                            = var.name
  resource_group_name             = var.resource_group_name
  location                        = var.location
  account_tier                    = "Standard"
  account_replication_type        = "LRS"
  min_tls_version                 = "TLS1_2"
  allow_nested_items_to_be_public = false
  shared_access_key_enabled       = false
  default_to_oauth_authentication = true
  local_user_enabled              = false
  public_network_access_enabled   = var.public_network_access_enabled
  dynamic "network_rules" {
    for_each = var.network_default_action == null ? [] : [var.network_default_action]
    content {
      default_action = network_rules.value
      bypass         = ["AzureServices"]
    }
  }
  tags = var.tags
}
resource "azurerm_storage_container" "incidents" {
  name                  = "incidents"
  storage_account_id    = azurerm_storage_account.this.id
  container_access_type = "private"
}
