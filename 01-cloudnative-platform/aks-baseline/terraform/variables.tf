variable "resource_group_name" {
  type = string
}

variable "location" {
  type    = string
  default = "eastus"
}

variable "cluster_name" {
  type = string
}

variable "kubernetes_version" {
  type    = string
  default = "1.30"
}

variable "tenant_id" {
  type = string
}

variable "log_analytics_workspace_id" {
  type = string
}

variable "system_node_vm_size" {
  type    = string
  default = "Standard_D4s_v5"
}

variable "system_node_count" {
  type    = number
  default = 3
}

variable "workload_node_vm_size" {
  type    = string
  default = "Standard_D8s_v5"
}

variable "workload_node_count" {
  type    = number
  default = 3
}

variable "tags" {
  type    = map(string)
  default = {}
}
