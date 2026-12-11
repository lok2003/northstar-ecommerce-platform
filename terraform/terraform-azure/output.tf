output "resource_group_name" {
  value = module.rg.resource_group_name
}

output "resource_group_location" {
  value = module.rg.resource_group_location
}

output "vnet_name" {
  value = module.vnet.vnet_name
}
output "vnet_id" {
  value = module.vnet.vnet_id
}


output "subnet_ids" {
  value = module.vnet.subnet_ids
}

output "nsg_name" {
  value = module.nsg.nsg_name
}

output "nsg_id" {
  value = module.nsg.nsg_id
}

output "container_name" {
  value = module.acr.container_registry_name
}

output "container_login" {
  value = module.acr.container_registry_login_server
}

output "cluster_name" {
  value = module.aks.cluster_name
}

output "cluster_node" {
  value = module.aks.node
}

output "cluster_id" {
  value = module.aks.cluster_id
}

output "aks_cluster_credentials" {
  value = "az aks get-credentials --resource-group ${var.resource_group.name} --name ${module.aks.cluster_name}"
}


output "aks_istio_enable_command" {
  description = "Command to enable AKS-managed Istio"
  value       = "az aks mesh enable --resource-group ${var.resource_group.name} --name ${module.aks.cluster_name} --revision asm-1-31"
}

output "aks_istio_ingress_gateway_command" {
  description = "Command to enable external AKS Istio ingress gateway"
  value       = "az aks mesh enable-ingress-gateway --resource-group ${var.resource_group.name} --name ${module.aks.cluster_name} --ingress-gateway-type external"
}