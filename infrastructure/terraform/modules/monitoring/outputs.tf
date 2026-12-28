output "workspace_id" { value = azurerm_log_analytics_workspace.this.id }
output "app_insights_id" { value = azurerm_application_insights.this.id }
output "app_insights_connection_string" {
  description = "Application Insights connection string for application telemetry"
  value       = azurerm_application_insights.this.connection_string
  sensitive   = true
}
