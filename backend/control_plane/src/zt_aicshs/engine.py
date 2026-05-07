from __future__ import annotations

import hashlib
import math
import time
from dataclasses import dataclass

from .models import (
    CyberFuture,
    FutureForecastRequest,
    HealingPlan,
    HealingPlanRequest,
    ImmuneObservation,
    MemoryAntibody,
    RiskLevel,
    SwarmCommand,
    SwarmCommandReceipt,
    TrustDecision,
    TrustSignal,
)


def _sigmoid(value: float) -> float:
    return 1.0 / (1.0 + math.exp(-value))


def _stable_id(prefix: str, payload: str) -> str:
    digest = hashlib.sha3_256(payload.encode("utf-8")).hexdigest()[:24]
    return f"{prefix}_{digest}"


@dataclass(frozen=True)
class TemporalTrustEngine:
    """Quantum-inspired zero-trust scoring using entropy and temporal decay."""

    entropy_weight: float = 0.36
    belief_weight: float = 1.25
    quorum_weight: float = 0.82
    risk_weight: float = 1.15
    decay_per_second: float = 0.0008

    def evaluate(self, signal: TrustSignal) -> TrustDecision:
        elapsed_seconds = signal.elapsed_ms / 1000.0
        raw = (
            self.belief_weight * signal.bayesian_belief
            + self.quorum_weight * signal.graph_quorum
            - self.entropy_weight * signal.entropy
            - self.risk_weight * signal.transformer_risk
            - self.decay_per_second * elapsed_seconds
        )
        score = round(_sigmoid(raw), 4)
        if score >= 0.78:
            level = RiskLevel.low
            ttl = 300_000
            policy = "allow-with-continuous-verification"
        elif score >= 0.55:
            level = RiskLevel.guarded
            ttl = 60_000
            policy = "step-up-auth-and-reduce-scope"
        elif score >= 0.35:
            level = RiskLevel.elevated
            ttl = 10_000
            policy = "read-only-or-shadow-route"
        else:
            level = RiskLevel.critical
            ttl = 1_000
            policy = "quarantine-and-require-quorum"

        reasons = [
            f"entropy={signal.entropy:.2f}",
            f"belief={signal.bayesian_belief:.2f}",
            f"quorum={signal.graph_quorum:.2f}",
            f"transformer_risk={signal.transformer_risk:.2f}",
        ]
        return TrustDecision(signal.subject_id, score, level, ttl, policy, reasons)


class CognitiveImmuneSystem:
    """Creates privacy-preserving attack memory antibodies from observations."""

    def create_memory_antibody(self, observation: ImmuneObservation) -> MemoryAntibody:
        lineage = "|".join(sorted(observation.tactic_ids))
        edges = "|".join(f"{a}->{b}" for a, b in sorted(observation.graph_edges))
        motifs = "|".join(sorted(observation.temporal_motifs))
        payload = f"{observation.service_id}:{lineage}:{edges}:{motifs}:{observation.xai_rationale}"
        dna = hashlib.sha3_512(payload.encode("utf-8")).hexdigest()
        confidence = round(min(0.99, 0.35 + observation.anomaly_score * 0.6 + len(observation.tactic_ids) * 0.01), 4)
        mutation = "tighten-egress-and-spawn-shadow" if confidence > 0.75 else "observe-and-federate-memory"
        return MemoryAntibody(_stable_id("ab", dna), dna, observation.service_id, mutation, confidence)


class PredictiveCyberTimeMachine:
    """Safe digital-twin future forecasting for defensive pre-mutation."""

    def forecast(self, request: FutureForecastRequest) -> list[CyberFuture]:
        base_goals = request.threat_goals or ["credential_drift", "lateral_movement", "data_access_anomaly"]
        futures: list[CyberFuture] = []
        for idx, goal in enumerate(base_goals[:5], start=1):
            probability = round(min(0.92, 0.12 + math.log1p(request.monte_carlo_paths) / 24 + idx * 0.035), 4)
            chain = ["initial_behavior_shift", goal, "trust_decay", "policy_mutation"]
            mutation = {
                1: "rotate-ephemeral-identity-and-narrow-egress",
                2: "inject-honeypot-clone-and-shadow-route",
            }.get(idx, "prewarm-shadow-infra-and-canary-patch")
            futures.append(
                CyberFuture(
                    future_id=_stable_id("future", f"{request.twin_scope}:{goal}:{idx}"),
                    probability=probability,
                    predicted_chain=chain,
                    defensive_mutation=mutation,
                    expected_risk_reduction=round(probability * 0.71, 4),
                )
            )
        return futures


class SelfHealingFabric:
    """Builds bounded self-healing plans with safety gates."""

    def plan(self, request: HealingPlanRequest) -> HealingPlan:
        actions = ["snapshot-runtime-evidence", "create-rollback-checkpoint"]
        approval = True
        if request.risk_level in {RiskLevel.elevated, RiskLevel.critical}:
            actions.extend(["create-shadow-deployment", "rotate-workload-identity", "apply-network-quarantine"])
        if request.allow_autonomous_mutation and request.risk_level != RiskLevel.low:
            actions.append("regenerate-container-dna-canary")
            approval = request.risk_level == RiskLevel.critical
        else:
            actions.append("prepare-human-reviewed-patch-plan")
        checkpoint = _stable_id("rollback", f"{request.workload}:{time.time_ns()}")
        return HealingPlan(_stable_id("heal", checkpoint), request.workload, actions, approval, checkpoint)


class SwarmDefenseCoordinator:
    """Dispatches bounded defensive swarm objectives."""

    def dispatch(self, command: SwarmCommand) -> SwarmCommandReceipt:
        accepted = max(1, min(command.max_agents, 2048))
        quorum = max(1, math.ceil(accepted * 0.34))
        return SwarmCommandReceipt(
            command_id=_stable_id("swarm", f"{command.scope}:{command.objective}:{command.ttl_seconds}"),
            accepted_agents=accepted,
            quorum_required=quorum,
            safety_policy="ttl-scoped-spiffe-signed-defensive-actions-only",
        )
