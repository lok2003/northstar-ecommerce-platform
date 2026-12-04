module "rg" {
  source         = "./modules/resource-group"
  resource_group = var.resource_group
}

module "vnet" {
  source         = "./modules/v-networking"
  resource_group = var.resource_group
  vnet           = var.vnet
  subnet         = var.subnet
  depends_on     = [module.rg]
}

module "nsg" {
  source         = "./modules/nsg"
  resource_group = var.resource_group
  subnet         = module.vnet.subnet_ids[1]
  nsg            = var.nsg
  rule           = var.rule
  depends_on     = [ module.rg, module.vnet ]
}

module "acr" {
  source         = "./modules/acr"
  resource_group = var.resource_group
  northstar_acr  = var.northstar_acr
  depends_on     = [ module.rg, module.vnet, module.nsg]
}

module "aks" {
  source         = "./modules/aks"
  resource_group = var.resource_group
  subnet         = module.vnet.subnet_ids[1]
  cluster        = var.cluster
  depends_on     = [module.rg, module.vnet, module.nsg, module.acr]
}
