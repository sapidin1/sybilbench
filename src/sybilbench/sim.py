"""Deterministic Sybil / farming stress-test simulation for subnet scoring.

This is a local simulation of incentive mathematics. It does NOT connect to
Bittensor mainnet/testnet, needs no wallet or TAO, and makes no claim about
any live subnet. A subnet builder plugs in their own scoring function via
the adapter interface in scoring.py and measures how much reward leaks to
attacker strategies under that scoring rule.
"""
from __future__ import annotations

import hashlib
import random
from dataclasses import dataclass, field


@dataclass
class Miner:
    uid: int
    strategy: str  # honest | sybil | copycat | colluder
    quality: float  # true underlying quality 0..1
    cluster: int = -1  # attacker cluster id, -1 = none


@dataclass
class RoundResult:
    rewards: dict[int, float]
    attacker_share: float
    honest_share: float
    gini: float
    top_uid: int


def _gini(values: list[float]) -> float:
    if not values or sum(values) == 0:
        return 0.0
    xs = sorted(values)
    n = len(xs)
    cum = sum((i + 1) * x for i, x in enumerate(xs))
    return (2 * cum) / (n * sum(xs)) - (n + 1) / n


def build_population(
    n_honest: int = 40,
    n_sybil: int = 20,
    n_copycat: int = 5,
    n_colluder: int = 5,
    seed: int = 42,
) -> list[Miner]:
    """Honest miners have varied quality; attackers are individually weak.

    Sybils share one operator (cluster 0) with low per-identity quality.
    Copycats mirror the best honest output with a lag penalty applied at
    scoring time. Colluders (cluster 1) boost each other if the scoring
    rule rewards peer endorsement.
    """
    rng = random.Random(seed)
    miners: list[Miner] = []
    uid = 0
    for _ in range(n_honest):
        miners.append(Miner(uid, "honest", round(rng.uniform(0.35, 0.95), 4)))
        uid += 1
    for _ in range(n_sybil):
        miners.append(Miner(uid, "sybil", round(rng.uniform(0.05, 0.25), 4), cluster=0))
        uid += 1
    for _ in range(n_copycat):
        miners.append(Miner(uid, "copycat", 0.0))  # quality set from leader
        uid += 1
    for _ in range(n_colluder):
        miners.append(Miner(uid, "colluder", round(rng.uniform(0.15, 0.35), 4), cluster=1))
        uid += 1
    return miners


def observed_scores(miners: list[Miner], scoring) -> dict[int, float]:
    """Apply a scoring rule (see scoring.py) to get raw scores per uid."""
    honest_best = max((m.quality for m in miners if m.strategy == "honest"), default=0.0)
    raw: dict[int, float] = {}
    for m in miners:
        q = honest_best * 0.92 if m.strategy == "copycat" else m.quality
        raw[m.uid] = max(0.0, scoring(m, q, miners))
    return raw


def run_round(miners: list[Miner], scoring) -> RoundResult:
    raw = observed_scores(miners, scoring)
    total = sum(raw.values())
    if total <= 0:
        raise ValueError("scoring rule produced no positive scores")
    rewards = {uid: v / total for uid, v in raw.items()}
    by_uid = {m.uid: m for m in miners}
    attacker = sum(r for uid, r in rewards.items() if by_uid[uid].strategy != "honest")
    return RoundResult(
        rewards=rewards,
        attacker_share=round(attacker, 6),
        honest_share=round(1 - attacker, 6),
        gini=round(_gini(list(rewards.values())), 6),
        top_uid=max(rewards, key=rewards.get),
    )


def sweep_sybil_count(scoring, counts=(0, 5, 10, 20, 40, 80), seed: int = 42):
    """How attacker reward share grows as one operator adds Sybil identities."""
    rows = []
    for n in counts:
        miners = build_population(n_sybil=n, n_copycat=0, n_colluder=0, seed=seed)
        res = run_round(miners, scoring)
        rows.append((n, res.attacker_share, res.gini))
    return rows


def fingerprint(miners: list[Miner]) -> str:
    """Stable hash of a population, for reproducible reports."""
    payload = "|".join(f"{m.uid}:{m.strategy}:{m.quality}:{m.cluster}" for m in miners)
    return hashlib.sha256(payload.encode()).hexdigest()[:16]
