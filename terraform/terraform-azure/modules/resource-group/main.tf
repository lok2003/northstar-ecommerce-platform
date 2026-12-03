resource "azurerm_resource_group" "northstar-rg" {
  name     = var.resource_group.name 
  location = var.resource_group.location
  tags = {
    Name : var.resource_group.name
  }
}
