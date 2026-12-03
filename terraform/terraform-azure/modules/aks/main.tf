resource "azurerm_kubernetes_cluster" "aks" {
  resource_group_name = var.resource_group.name
  location            = var.resource_group.location
  name                = var.cluster.name       # "k8s"
  dns_prefix          = var.cluster.dns_prefix #  "dns"
  default_node_pool {
    name           = var.cluster.node_pool_name #"agentpool"
    vm_size        = var.cluster.vm_size
    node_count     = var.cluster.node_count
    vnet_subnet_id = var.subnet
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
  tags = {
    Name : var.resource_group.name
  }
}
