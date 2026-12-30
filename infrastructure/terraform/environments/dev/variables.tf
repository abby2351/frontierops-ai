variable "subscription_id" {
  type = string
}
variable "prevent_resource_group_deletion_if_not_empty" {
  description = "Keep AzureRM's non-empty resource group deletion safeguard enabled unless an explicitly approved destroy run disables it."
  type        = bool
  default     = true
}
variable "location" {
  type    = string
  default = "canadacentral"
}
variable "suffix" {
  type        = string
  description = "Globally unique lowercase letters/numbers, 4-8 characters"
  validation {
    condition     = can(regex("^[a-z0-9]{4,8}$", var.suffix))
    error_message = "Use 4-8 lowercase letters/numbers."
  }
}
variable "entra_tenant_id" {
  description = "Microsoft Entra tenant that issues API access tokens"
  type        = string
}
variable "entra_api_audience" {
  description = "Application ID (audience) of the FrontierOps API app registration"
  type        = string
}
locals {
  prefix = "fo-dev-${var.suffix}"
  tags = {
    DateCreated = "12/26/2026"
    project     = "frontierops-ai"
    environment = "dev"
    managed_by  = "terraform"
  }
}
