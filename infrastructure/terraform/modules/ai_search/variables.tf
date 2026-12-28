variable "name" { type = string }
variable "location" { type = string }
variable "tags" { type = map(string) }
variable "resource_group_name" { type = string }
variable "public_network_access_enabled" {
  description = "Whether the search service accepts traffic from public networks"
  type        = bool
  default     = true
}
