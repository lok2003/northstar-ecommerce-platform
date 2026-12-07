resource "azurerm_kubernetes_cluster" "aks" {
  resource_group_name = var.resource_group.name
  location            = var.resource_group.location
  name                = var.cluster.name
  dns_prefix          = var.cluster.dns_prefix
  default_node_pool {
    name                 = var.cluster.node_pool_name
    vm_size              = var.cluster.vm_size
    node_count           = var.cluster.node_count
    vnet_subnet_id       = var.subnet
    auto_scaling_enabled = var.cluster.auto_scaling_enabled 
    min_count            = var.cluster.min_count
    max_count            = var.cluster.max_count
  }
  identity {
    type = "SystemAssigned"
  }
  network_profile {
    network_plugin    = "kubenet"
    load_balancer_sku = "standard"
    service_cidr      = var.cluster.service_cidr
    dns_service_ip    = var.cluster.dns_service_ip
  }
  node_provisioning_profile {
    mode = "Manual"
  }
  lifecycle {
    ignore_changes = [
      default_node_pool[0].node_count
    ]
  }
  tags = {
    Name : var.resource_group.name
  }
}

resource "azurerm_kubernetes_cluster_node_pool" "cas" {
  name                  = "agentpool"
  kubernetes_cluster_id = azurerm_kubernetes_cluster.aks.id
  vm_size               = var.cluster.vm_size
  auto_scaling_enabled  = var.cluster.auto_scaling_enabled
  min_count             = var.cluster.min_count
  max_count             = var.cluster.max_count
}
