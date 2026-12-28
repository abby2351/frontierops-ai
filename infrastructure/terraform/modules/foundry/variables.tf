variable "name" { type = string }
variable "location" { type = string }
variable "tags" { type = map(string) }
variable "resource_group_id" { type = string }
variable "public_network_access_enabled" {
  description = "Whether the Foundry account accepts traffic from public networks"
  type        = bool
  default     = true
}
variable "project_name" {
  description = "Name of the Microsoft Foundry project"
  type        = string
}
variable "project_display_name" {
  description = "Display name of the Microsoft Foundry project"
  type        = string
  default     = "FrontierOps Incident Investigation"
}
variable "model_deployment_name" {
  description = "Name of the Foundry model deployment"
  type        = string
  default     = "gpt-5.2"
}
variable "model_name" {
  description = "Azure OpenAI model name"
  type        = string
  default     = "gpt-5.2"
}
variable "model_version" {
  description = "Pinned Azure OpenAI model version"
  type        = string
  default     = "2025-12-11"
}
variable "model_sku_name" {
  description = "Azure model deployment SKU"
  type        = string
  default     = "GlobalStandard"
}
variable "model_capacity" {
  description = "Model deployment capacity in Azure quota units"
  type        = number
  default     = 10
}
