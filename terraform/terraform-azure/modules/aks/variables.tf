variable "resource_group" {
  type = object({
    name     = string
    location = string
  })
}

variable "subnet" {
  type = string
}

variable "cluster" {
  type = object({
    name           = string
    dns_prefix     = string
    node_count     = number
    node_pool_name = string
    vm_size        = string
    service_cidr   = string
    dns_service_ip = string
  })
}
