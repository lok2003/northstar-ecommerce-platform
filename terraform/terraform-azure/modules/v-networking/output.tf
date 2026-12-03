output "vnet_name" {
  value = azurerm_virtual_network.vnet_northstar.name
}

output "vnet_id" {
  value = azurerm_virtual_network.vnet_northstar.id
}

output "subnet_ids" {
  value = azurerm_subnet.subnet_northstar[*].id
}

