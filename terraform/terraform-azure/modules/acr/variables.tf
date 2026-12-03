variable "resource_group" {
  type = object({
    name     = string
    location = string
  })
}

variable "northstar_acr" {
  type = object({
    name          = string
    sku           = string
    admin_enabled = bool
  })
}
