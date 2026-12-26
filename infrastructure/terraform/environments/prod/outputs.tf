output "resource_group_name" { value = module.rg.name }
output "web_app_hostname" { value = module.hosting.hostname }
output "foundry_account_id" { value = module.foundry.id }
output "foundry_project_id" { value = module.foundry.project_id }
output "foundry_openai_endpoint" { value = module.foundry.openai_endpoint }
output "foundry_model_deployment" { value = module.foundry.model_deployment_name }
