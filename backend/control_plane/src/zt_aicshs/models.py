from __future__ import annotations

from enum import Enum
from typing import Any
from pydantic import BaseModel, Field


class RiskLevel(str, Enum):
    low = "low"
    guarded = "guarded"
    elevated = "elevated"
    critical = "critical"


class TrustSignal(BaseModel):
    subject_id: str = Field(..., examples=["spiffe://prod/ns/payments/sa/api"])
    behavioral_events: list[str] = Field(default_factory=list)
    entropy: float = Field(ge=0.0, le=10.0)
    bayesian_belief: float = Field(ge=0.0, le=1.0)
    graph_quorum: float = Field(ge=0.0, le=1.0)
    elapsed_ms: int = Field(ge=0)
    transformer_risk: float = Field(default=0.0, ge=0.0, le=1.0)


class TrustDecision(BaseModel):
    subject_id: str
    trust_score: float
    risk_level: RiskLevel
    token_ttl_ms: int
    recommended_policy: str
    xai_reasons: list[str]


class ImmuneObservation(BaseModel):
    service_id: str
    tactic_ids: list[str] = Field(default_factory=list)
    graph_edges: list[tuple[str, str]] = Field(default_factory=list)
    temporal_motifs: list[str] = Field(default_factory=list)
    anomaly_score: float = Field(ge=0.0, le=1.0)
    xai_rationale: str = ""


class MemoryAntibody(BaseModel):
    antibody_id: str
    attack_memory_dna: str
    service_id: str
    mutation_hint: str
    confidence: float


class FutureForecastRequest(BaseModel):
    twin_scope: str
    horizon_minutes: int = Field(default=60, ge=1, le=10080)
    monte_carlo_paths: int = Field(default=512, ge=1, le=100000)
    threat_goals: list[str] = Field(default_factory=list)


class CyberFuture(BaseModel):
    future_id: str
    probability: float
    predicted_chain: list[str]
    defensive_mutation: str
    expected_risk_reduction: float


class HealingPlanRequest(BaseModel):
    workload: str
    risk_level: RiskLevel
    evidence: dict[str, Any] = Field(default_factory=dict)
    allow_autonomous_mutation: bool = False


class HealingPlan(BaseModel):
    plan_id: str
    workload: str
    actions: list[str]
    requires_human_approval: bool
    rollback_checkpoint: str


class SwarmCommand(BaseModel):
    scope: str
    ttl_seconds: int = Field(default=300, ge=1, le=3600)
    objective: str
    max_agents: int = Field(default=100, ge=1, le=10000)


class SwarmCommandReceipt(BaseModel):
    command_id: str
    accepted_agents: int
    quorum_required: int
    safety_policy: str
