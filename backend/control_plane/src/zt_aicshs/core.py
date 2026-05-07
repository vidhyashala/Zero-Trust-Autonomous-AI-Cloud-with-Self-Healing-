from __future__ import annotations

import hashlib
import math
from collections import Counter


def sigmoid(value: float) -> float:
    return 1.0 / (1.0 + math.exp(-value))


def behavioral_entropy(events: list[str]) -> float:
    if not events:
        return 0.0
    total = len(events)
    return -sum((count / total) * math.log(count / total) for count in Counter(events).values())


def temporal_trust_score(entropy: float, bayesian_belief: float, graph_quorum: float, transformer_risk: float, elapsed_ms: int) -> float:
    raw = 1.25 * bayesian_belief + 0.82 * graph_quorum - 0.36 * entropy - 1.15 * transformer_risk - 0.0008 * (elapsed_ms / 1000.0)
    return round(sigmoid(raw), 4)


def attack_memory_dna(parts: list[str]) -> str:
    payload = "\x00".join(parts)
    return hashlib.sha3_512(payload.encode("utf-8")).hexdigest()
