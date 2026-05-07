# ZT-AICSHS Streaming Topology

Kafka topics:

- `zt.raw.cloudtrail`
- `zt.raw.kubernetes_audit`
- `zt.raw.sysmon`
- `zt.raw.zeek`
- `zt.raw.falco`
- `zt.features.temporal_trust`
- `zt.features.immune_graph`
- `zt.decisions.policy_mutation`
- `zt.audit.immutable_hashes`

Flink jobs:

1. `NormalizeCyberObservationSchema`
2. `BehavioralEntropyWindows`
3. `TemporalGraphFeatureBuilder`
4. `TrustDecisionJoiner`
5. `CyberFutureFeedbackLoop`
