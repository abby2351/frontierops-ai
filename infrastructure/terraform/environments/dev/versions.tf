terraform {
  required_version = ">= 1.7.0"

  backend "azurerm" {
    resource_group_name  = "rg-frontierops-tfstate"
    storage_account_name = "stfrontieropstf366178"
    container_name       = "tfstate"
    key                  = "frontierops/dev/terraform.tfstate"

    use_azuread_auth = true
    use_cli          = true
  }
  required_providers {
    azurerm = {
      source  = "hashicorp/azurerm"
      version = "~> 4.0"
    }
    azapi = {
      source  = "Azure/azapi"
      version = "~> 2.5"
    }
  }
}
provider "azurerm" {
  features {
    resource_group {
      prevent_deletion_if_contains_resources = var.prevent_resource_group_deletion_if_not_empty
    }
  }
  subscription_id     = var.subscription_id
  storage_use_azuread = true
}
provider "azapi" {
  subscription_id = var.subscription_id
}
