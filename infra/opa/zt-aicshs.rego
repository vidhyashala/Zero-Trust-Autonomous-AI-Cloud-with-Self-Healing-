package ztaicshs.autonomy

default allow = false

allow {
  input.action.type == "observe"
}

allow {
  input.action.type == "mutate"
  input.risk_level != "critical"
  input.trust_score >= 0.35
}

requires_human_approval {
  input.action.type == "mutate"
  input.risk_level == "critical"
}
