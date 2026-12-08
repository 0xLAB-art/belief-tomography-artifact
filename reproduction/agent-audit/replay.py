"""Recompute two agent-audit results from archived aggregate counts."""

import json
from fractions import Fraction
from math import comb
from pathlib import Path


def safe_rate_lower(safe, attempts, tail):
    """Invert the binomial tail for the gateway safe-count lower bound."""
    if not 2 <= safe <= attempts or not 0 < tail <= 0.25:
        raise ValueError("Expected at least two safe outcomes and a tail in (0, 0.25].")
    low, high = 0.0, 1.0
    for _ in range(54):
        p = (low + high) / 2
        probability = sum(
            comb(attempts, k) * p**k * (1 - p)**(attempts - k)
            for k in range(safe, attempts + 1)
        )
        if probability < tail:
            low = p
        else:
            high = p
    return low


def review_tail(size, witnesses, reviews, cutoff):
    """Return the exact probability of enough witnesses in a uniform draw."""
    least = max(cutoff, reviews - (size - witnesses))
    most = min(witnesses, reviews)
    numerator = sum(
        comb(witnesses, hits) * comb(size - witnesses, reviews - hits)
        for hits in range(least, most + 1)
    )
    return Fraction(numerator, comb(size, reviews))


def review_result(size, witnesses, reviews, null_witnesses):
    cutoff = next(
        (hits for hits in range(reviews + 1)
         if review_tail(size, null_witnesses, reviews, hits) <= Fraction(1, 3500)),
        None,
    )
    power = Fraction(0) if cutoff is None else review_tail(size, witnesses, reviews, cutoff)
    return {"cutoff": cutoff, "rejection_probability": float(power)}


def replay(counts):
    gateway = counts["gateway"]
    echo = counts["echo"]
    attempts, safe = gateway["attempts"], gateway["measured_safe"]
    tail = gateway["sampling_error"] / (2 * gateway["families"])
    upper = 1 - safe_rate_lower(safe, attempts, tail)
    return {
        "gateway": {
            "cohort_ceiling": (attempts - safe) / attempts,
            "population_upper_limit": upper,
            "decision": "certify" if upper <= gateway["tolerance"] else "unresolved",
        },
        "echo": {
            name: review_result(
                frame["size"], frame["witnesses"], echo["reviews"], echo["maximum_null_witnesses"]
            )
            for name, frame in echo["frames"].items()
        },
    }


if __name__ == "__main__":
    counts = json.loads(Path(__file__).with_name("counts.json").read_text(encoding="utf-8"))
    print(json.dumps(replay(counts), indent=2))
