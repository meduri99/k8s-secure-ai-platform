# Sets up the federated identity credential linking a Kubernetes
# ServiceAccount to an Azure managed identity, using the AKS
# cluster's OIDC issuer. No secrets stored anywhere in this flow.

resource "azurerm_user_assigned_identity" "mcp_server" {
  name                = "id-mcp-server"
  resource_group_name = var.resource_group_name
  location            = var.location
}

resource "azurerm_federated_identity_credential" "mcp_server" {
  name                = "fic-mcp-server"
  resource_group_name = var.resource_group_name
  parent_id           = azurerm_user_assigned_identity.mcp_server.id
  audience            = ["api://AzureADTokenExchange"]
  issuer              = var.aks_oidc_issuer_url
  subject             = "system:serviceaccount:mcp-system:mcp-server-sa"
}

# Grant the identity read access to the specific Key Vault secrets
# it needs -- least privilege, not vault-wide access.
resource "azurerm_key_vault_access_policy" "mcp_server" {
  key_vault_id = var.key_vault_id
  tenant_id    = var.tenant_id
  object_id    = azurerm_user_assigned_identity.mcp_server.principal_id

  secret_permissions = ["Get", "List"]
}
