terraform {
  required_version = ">= 1.6.0"
}

variable "cluster_name" {
  type    = string
  default = "zt-aicshs"
}

locals {
  security_components = ["spire", "istio", "opa", "vault", "falco", "kafka", "flink", "neo4j", "milvus", "postgresql", "redis"]
}

output "zt_aicshs_blueprint" {
  value = {
    cluster_name        = var.cluster_name
    confidential_nodes  = true
    quantum_safe_crypto = true
    components          = local.security_components
  }
}
