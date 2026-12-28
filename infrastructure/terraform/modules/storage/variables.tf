variable "name" { type = string }
variable "location" { type = string }
variable "tags" { type = map(string) }
variable "resource_group_name" { type = string }
variable "public_network_access_enabled" {
  description = "Whether the storage account accepts traffic from public networks"
  type        = bool
  default     = true
}
variable "network_default_action" {
  description = "Optional default action for the storage account network rules"
  type        = string
  default     = null
  nullable    = true
}
