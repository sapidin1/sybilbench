"""CLI: python -m sybilbench.cli report | sweep"""
from __future__ import annotations

import argparse
import sys

from .scoring import REFERENCE_RULES
from .sim import build_population, fingerprint, run_round, sweep_sybil_count


def cmd_report(seed: int) -> int:
    miners = build_population(seed=seed)
    counts = {}
    for m in miners:
        counts[m.strategy] = counts.get(m.strategy, 0) + 1
    print(f"population: {counts}  fingerprint={fingerprint(miners)} seed={seed}")
    print(f"{'scoring rule':<20} {'attacker share':>15} {'honest share':>13} {'gini':>8} {'top uid':>8}")
    for name, rule in REFERENCE_RULES.items():
        r = run_round(miners, rule)
        print(f"{name:<20} {r.attacker_share:>15.4f} {r.honest_share:>13.4f} {r.gini:>8.4f} {r.top_uid:>8}")
    print("\nNote: local simulation of scoring mathematics only.")
    print("No Bittensor network, wallet, or TAO involved.")
    return 0


def cmd_sweep(seed: int) -> int:
    print("Attacker reward share as one operator adds Sybil identities")
    print("(40 honest miners, no copycats/colluders)")
    header = f"{'sybils':>7}" + "".join(f"{name:>20}" for name in REFERENCE_RULES)
    print(header)
    sweeps = {name: dict((n, share) for n, share, _ in sweep_sybil_count(rule, seed=seed))
              for name, rule in REFERENCE_RULES.items()}
    for n in (0, 5, 10, 20, 40, 80):
        print(f"{n:>7}" + "".join(f"{sweeps[name][n]:>20.4f}" for name in REFERENCE_RULES))
    return 0


def main(argv=None) -> int:
    p = argparse.ArgumentParser(prog="sybilbench")
    sub = p.add_subparsers(dest="cmd", required=True)
    for name in ("report", "sweep"):
        sp = sub.add_parser(name)
        sp.add_argument("--seed", type=int, default=42)
    args = p.parse_args(argv)
    return cmd_report(args.seed) if args.cmd == "report" else cmd_sweep(args.seed)


if __name__ == "__main__":
    sys.exit(main())
