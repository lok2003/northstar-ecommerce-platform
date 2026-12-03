variable "resource_group" {
  type = object({
    name     = string
    location = string
  })
}

variable "vnet" {
  type = object({
    name          = string
    address_space = string
  })
}

variable "subnet" {
  type = list(object({
    name             = string
    address_prefixes = list(string)
    type             = string
  }))
}