use std::hash::{Hash, Hasher};

pub fn behavioral_entropy(events: &[&str]) -> f64 {
    if events.is_empty() {
        return 0.0;
    }
    let mut counts = std::collections::HashMap::<&str, usize>::new();
    for event in events {
        *counts.entry(event).or_insert(0) += 1;
    }
    let total = events.len() as f64;
    counts
        .values()
        .map(|count| {
            let p = *count as f64 / total;
            -p * p.ln()
        })
        .sum()
}

pub fn temporal_trust_decay(initial: f64, elapsed_ms: u64, lambda: f64) -> f64 {
    let decayed = initial * (-(lambda * elapsed_ms as f64 / 1000.0)).exp();
    decayed.clamp(0.0, 1.0)
}

pub fn attack_memory_dna(parts: &[&str]) -> String {
    // Dependency-free deterministic digest placeholder for constrained builds.
    // Production profiles should swap this for a NIST post-quantum-approved
    // hash/signature binding at the audit-chain boundary.
    let mut output = String::new();
    for domain in 0..8_u64 {
        let mut hasher = std::collections::hash_map::DefaultHasher::new();
        domain.hash(&mut hasher);
        for part in parts {
            part.hash(&mut hasher);
        }
        output.push_str(&format!("{:016x}", hasher.finish()));
    }
    output
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn entropy_is_zero_for_empty() {
        assert_eq!(behavioral_entropy(&[]), 0.0);
    }

    #[test]
    fn trust_decays() {
        assert!(temporal_trust_decay(1.0, 10_000, 0.1) < 1.0);
    }

    #[test]
    fn dna_is_stable() {
        assert_eq!(
            attack_memory_dna(&["a", "b"]),
            attack_memory_dna(&["a", "b"])
        );
        assert_eq!(attack_memory_dna(&["a", "b"]).len(), 128);
    }
}
