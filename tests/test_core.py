from zt_aicshs.core import attack_memory_dna, behavioral_entropy, temporal_trust_score


def test_entropy_empty_is_zero() -> None:
    assert behavioral_entropy([]) == 0.0


def test_trust_degrades_with_entropy() -> None:
    low_entropy = temporal_trust_score(entropy=0.1, bayesian_belief=0.9, graph_quorum=0.8, transformer_risk=0.1, elapsed_ms=1000)
    high_entropy = temporal_trust_score(entropy=8.0, bayesian_belief=0.9, graph_quorum=0.8, transformer_risk=0.1, elapsed_ms=1000)
    assert low_entropy > high_entropy


def test_attack_memory_dna_is_stable() -> None:
    first = attack_memory_dna(["service", "TA0001", "burst"])
    second = attack_memory_dna(["service", "TA0001", "burst"])
    assert first == second
    assert len(first) == 128
