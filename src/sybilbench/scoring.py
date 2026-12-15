"""Scoring-rule adapter interface + reference rules.

A scoring rule is any callable: (miner, observed_quality, population) -> float.
Subnet builders plug in their own rule; the three references below show the
contrast SybilBench is built to measure. These are illustrative rules, not
copies of any live subnet's mechanism.
"""
from __future__ import annotations


def naive_linear(miner, quality, population):
    """Reward proportional to observed quality. Sybil-friendly baseline:
    splitting one operator across many weak identities still sums up."""
    return quality


def threshold_gate(threshold: float = 0.30):
    """Zero reward below a quality floor. Kills weak Sybils, but also
    honest newcomers below the floor (the inclusion trade-off)."""

    def rule(miner, quality, population):
        return quality if quality >= threshold else 0.0

    return rule


def quadratic_dampening(miner, quality, population):
    """Reward proportional to quality^2. Concentrates reward on the best
    miners; weak identities contribute almost nothing in aggregate."""
    return quality * quality


def peer_endorsement(miner, quality, population):
    """Quality plus a bonus per same-cluster peer. Deliberately vulnerable
    reference: shows how endorsement-style rules invite collusion rings."""
    peers = sum(
        1 for m in population if m.cluster >= 0 and m.cluster == miner.cluster and m.uid != miner.uid
    )
    return quality + 0.05 * peers


REFERENCE_RULES = {
    "naive_linear": naive_linear,
    "threshold_0.30": threshold_gate(0.30),
    "quadratic": quadratic_dampening,
    "peer_endorsement": peer_endorsement,
}
