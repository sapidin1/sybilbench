"""Example: plug in your own subnet scoring rule (adapter interface).

Run: PYTHONPATH=src python3 examples/custom_rule.py
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from sybilbench.sim import build_population, run_round


def my_subnet_rule(miner, quality, population):
    # Example only: soft floor + quadratic dampening.
    return 0.0 if quality < 0.20 else quality ** 1.5


if __name__ == "__main__":
    miners = build_population()
    r = run_round(miners, my_subnet_rule)
    print(f"custom rule attacker share: {r.attacker_share:.4f}")
    print(f"custom rule honest share:   {r.honest_share:.4f}")
    print(f"gini: {r.gini:.4f}  top uid: {r.top_uid}")
