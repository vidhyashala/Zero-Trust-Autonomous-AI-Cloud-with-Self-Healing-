path "zt-aicshs/ephemeral/*" {
  capabilities = ["create", "read", "update", "delete", "list"]
}

path "zt-aicshs/audit/*" {
  capabilities = ["create", "read", "list"]
}
