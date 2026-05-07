"""Research model skeletons for ZT-AICSHS.

The classes are intentionally lightweight so the repository can run in small CI
while preserving production extension points for PyTorch, Transformers, GNNs,
LSTMs, autoencoders, diffusion anomaly synthesis, and RL policy loops.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Protocol


class TensorLike(Protocol):
    """Protocol used so lightweight installs do not require GPU ML libraries."""


class TemporalTrustTransformerSpec:
    """PyTorch implementation spec for a transformer trust encoder.

    Production implementation: `nn.Embedding -> nn.TransformerEncoder ->
    LayerNorm -> Linear -> Sigmoid`, trained with masked-event modeling and
    calibrated with Bayesian trust labels.
    """

    framework = "PyTorch + HuggingFace Transformers"
    inputs = ["event_token_ids", "identity_graph_context", "session_time_delta"]
    output = "trust_risk_probability"


class AttackTimelineLSTMSpec:
    """PyTorch LSTM/TCN implementation spec for neural timeline prediction."""

    framework = "PyTorch"
    inputs = ["temporal_security_features", "mitre_stage_ids", "cloud_resource_state"]
    output = "next_stage_attack_probability"


class ImmuneAutoencoderSpec:
    """Autoencoder implementation spec for normal service-cell behavior."""

    framework = "PyTorch/TensorFlow exportable"
    inputs = ["service_cell_feature_vector"]
    output = "reconstruction_novelty_score"


@dataclass
class TrainingStage:
    name: str
    dataset_refs: list[str]
    objective: str
    distributed: bool = True


TRAINING_PLAN: list[TrainingStage] = [
    TrainingStage("masked-event-transformer-pretraining", ["CloudTrail", "Kubernetes audit", "Sysmon", "Zeek"], "self-supervised masked event recovery"),
    TrainingStage("immune-gnn-lineage-learning", ["MITRE ATT&CK", "CICIDS2017", "UNSW-NB15", "TON_IoT"], "attack memory DNA embedding"),
    TrainingStage("timeline-risk-forecasting", ["CICDDoS2019", "Bot-IoT", "CTU-13", "DARPA"], "future attack stage prediction"),
    TrainingStage("safe-synthetic-generation", ["sanitized VirusShare metadata", "cyber-range traces"], "defensive anomaly synthesis"),
    TrainingStage("multi-agent-rl-mutation", ["digital twin rollouts"], "risk-reducing healing and swarm policy"),
]


def describe_training_plan() -> list[dict[str, Any]]:
    return [stage.__dict__ for stage in TRAINING_PLAN]
