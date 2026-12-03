resource "azurerm_container_registry" "acr" {
  resource_group_name = var.resource_group.name
  location            = var.resource_group.location
  name                = var.northstar_acr.name
  sku                 = var.northstar_acr.sku
  admin_enabled       = var.northstar_acr.admin_enabled
}
