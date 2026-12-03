resource "azurerm_virtual_network" "vnet_northstar" {
  resource_group_name = var.resource_group.name
  location            = var.resource_group.location
  name                = var.vnet.name
  address_space       = [var.vnet.address_space]
  tags = {
    Name : var.resource_group.name
  }
}

resource "azurerm_subnet" "subnet_northstar" {
  resource_group_name  = var.resource_group.name
  virtual_network_name = azurerm_virtual_network.vnet_northstar.name
  count                = length(var.subnet)
  name                 = var.subnet[count.index].name
  address_prefixes     = var.subnet[count.index].address_prefixes

}
