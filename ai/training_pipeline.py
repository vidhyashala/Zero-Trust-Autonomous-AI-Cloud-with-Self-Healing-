from __future__ import annotations

from ai.models import describe_training_plan


def build_distributed_training_manifest() -> dict[str, object]:
    """Return a production-oriented training manifest for Ray/Kubernetes."""
    return {
        "orchestrator": "Ray on Kubernetes",
        "privacy": "federated secure aggregation with clipped/noised gradients",
        "stages": describe_training_plan(),
        "model_registry": "signed OCI artifacts with SBOM and evaluation cards",
        "robustness": ["adversarial replay", "drift stress", "calibration", "policy-regret analysis"],
    }


if __name__ == "__main__":
    import json

    print(json.dumps(build_distributed_training_manifest(), indent=2))
