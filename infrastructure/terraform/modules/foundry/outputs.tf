output "id" { value = azapi_resource.account.id }
output "project_id" {
  description = "Microsoft Foundry project resource ID"
  value       = azapi_resource.project.id
}
output "openai_endpoint" {
  description = "Azure OpenAI v1 account endpoint (append /openai/v1/)"
  value       = "https://${var.name}.openai.azure.com"
}
output "model_deployment_name" {
  description = "Name of the deployed Foundry model"
  value       = azapi_resource.model_deployment.name
}