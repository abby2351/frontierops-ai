variable "name" { type = string }
variable "location" { type = string }
variable "tags" { type = map(string) }
variable "identity_id" { type = string }
variable "resource_group_name" { type = string }
variable "app_settings" {
  description = "Application settings passed to the web app"
  type        = map(string)
  default     = {}
}
variable "public_network_access_enabled" {
  description = "Whether the web app accepts traffic from public networks"
  type        = bool
  default     = true
}
