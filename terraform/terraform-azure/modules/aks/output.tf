output "cluster_name" {
  value = azurerm_kubernetes_cluster.aks.name
}

output "node" {
  value = azurerm_kubernetes_cluster.aks.node_resource_group
}

output "cluster_id" {
  value = azurerm_kubernetes_cluster.aks.id 
}

