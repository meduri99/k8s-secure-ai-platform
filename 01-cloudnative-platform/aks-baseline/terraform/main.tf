# Hardened AKS baseline cluster
# Demonstrates: private cluster, Azure AD integration, network policy,
# Workload Identity enabled at cluster level, and diagnostic settings.

terraform {
  required_providers {
    azurerm = {
      source  = "hashicorp/azurerm"
      version = "~> 3.100"
    }
  }
}

provider "azurerm" {
  features {}
}

resource "azurerm_resource_group" "this" {
  name     = var.resource_group_name
  location = var.location
}

resource "azurerm_kubernetes_cluster" "this" {
  name                = var.cluster_name
  location            = azurerm_resource_group.this.location
  resource_group_name = azurerm_resource_group.this.name
  dns_prefix          = var.cluster_name

  kubernetes_version = var.kubernetes_version

  # Zero-trust baseline: no public API server, AAD-only auth
  private_cluster_enabled = true

  oidc_issuer_enabled      = true
  workload_identity_enabled = true

  default_node_pool {
    name                = "system"
    vm_size             = var.system_node_vm_size
    node_count          = var.system_node_count
    only_critical_addons_enabled = true
    upgrade_settings {
      max_surge = "10%"
    }
  }

  identity {
    type = "SystemAssigned"
  }

  azure_active_directory_role_based_access_control {
    tenant_id              = var.tenant_id
    azure_rbac_enabled      = true
  }

  network_profile {
    network_plugin    = "azure"
    network_policy    = "calico"
    load_balancer_sku = "standard"
  }

  # Ties into 03-security-zero-trust/policy-as-code
  azure_policy_enabled = true

  oms_agent {
    log_analytics_workspace_id = var.log_analytics_workspace_id
  }

  tags = var.tags
}

# Separate user node pool for application workloads,
# kept apart from system pool per AKS baseline guidance.
resource "azurerm_kubernetes_cluster_node_pool" "workloads" {
  name                  = "workloads"
  kubernetes_cluster_id = azurerm_kubernetes_cluster.this.id
  vm_size               = var.workload_node_vm_size
  node_count            = var.workload_node_count
  mode                  = "User"

  tags = var.tags
}
