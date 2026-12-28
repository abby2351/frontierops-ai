resource "azurerm_search_service" "this" {
  name                          = var.name
  resource_group_name           = var.resource_group_name
  location                      = var.location
  sku                           = "basic"
  local_authentication_enabled  = false
  public_network_access_enabled = var.public_network_access_enabled
  tags                          = var.tags
}
