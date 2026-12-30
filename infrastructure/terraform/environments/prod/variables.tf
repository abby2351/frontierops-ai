variable "subscription_id" {
  type = string
}
variable "prevent_resource_group_deletion_if_not_empty" {
  description = "Keep AzureRM's non-empty resource group deletion safeguard enabled unless an explicitly approved destroy run disables it."
  type        = bool
  default     = true
}
variable "entra_tenant_id" {
  description = "Microsoft Entra tenant that issues production API access tokens"
  type        = string
  validation {
    condition     = can(regex("^[0-9a-fA-F]{8}-([0-9a-fA-F]{4}-){3}[0-9a-fA-F]{12}$", var.entra_tenant_id))
    error_message = "Use the production Microsoft Entra tenant GUID."
  }
}
variable "entra_api_audience" {
  description = "Client/application ID audience for the production API access token"
  type        = string
  validation {
    condition     = can(regex("^[0-9a-fA-F]{8}-([0-9a-fA-F]{4}-){3}[0-9a-fA-F]{12}$", var.entra_api_audience))
    error_message = "Use the production API application client ID GUID."
  }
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
locals {
  prefix = "fo-prod-${var.suffix}"
  tags = {
    DateCreated = "12/28/2026"
    project     = "frontierops-ai"
    environment = "prod"
    managed_by  = "terraform"
  }
}
