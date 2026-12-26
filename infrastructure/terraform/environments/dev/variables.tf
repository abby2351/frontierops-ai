variable "subscription_id" {
  type = string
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
  prefix = "fo-dev-${var.suffix}"
  tags = {
    DateCreated = "12/26/2026"
    project     = "frontierops-ai"
    environment = "dev"
    managed_by  = "terraform"
  }
}
