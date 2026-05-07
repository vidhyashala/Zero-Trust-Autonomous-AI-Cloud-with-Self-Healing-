from __future__ import annotations

import uvicorn
from fastapi import FastAPI

from .engine import CognitiveImmuneSystem, PredictiveCyberTimeMachine, SelfHealingFabric, SwarmDefenseCoordinator, TemporalTrustEngine
from .models import FutureForecastRequest, HealingPlanRequest, ImmuneObservation, SwarmCommand, TrustSignal

app = FastAPI(
    title="ZT-AICSHS Control Plane",
    version="0.1.0",
    description="Autonomous zero-trust, cognitive immune, self-healing cloud security control plane.",
)
trust_engine = TemporalTrustEngine()
immune_system = CognitiveImmuneSystem()
time_machine = PredictiveCyberTimeMachine()
healing_fabric = SelfHealingFabric()
swarm = SwarmDefenseCoordinator()


@app.get("/healthz")
def healthz() -> dict[str, str]:
    return {"status": "ok", "system": "zt-aicshs"}


@app.get("/v1/architecture")
def architecture() -> dict[str, list[str]]:
    return {
        "modules": ["CDIS", "QZTE", "ASHCF", "SDAA", "PCATM"],
        "stores": ["Neo4j", "Milvus", "PostgreSQL", "Redis", "Immutable Audit Chain"],
        "enforcement": ["Istio", "OPA", "SPIFFE/SPIRE", "Vault", "Falco", "eBPF"],
    }


@app.post("/v1/trust/evaluate")
def evaluate_trust(signal: TrustSignal):
    return trust_engine.evaluate(signal)


@app.post("/v1/immune/memory-antibody")
def create_memory_antibody(observation: ImmuneObservation):
    return immune_system.create_memory_antibody(observation)


@app.post("/v1/futures/forecast")
def forecast_futures(request: FutureForecastRequest):
    return time_machine.forecast(request)


@app.post("/v1/heal/plan")
def plan_healing(request: HealingPlanRequest):
    return healing_fabric.plan(request)


@app.post("/v1/swarm/command")
def command_swarm(command: SwarmCommand):
    return swarm.dispatch(command)


def main() -> None:
    uvicorn.run("zt_aicshs.api:app", host="0.0.0.0", port=8080, reload=False)


if __name__ == "__main__":
    main()
