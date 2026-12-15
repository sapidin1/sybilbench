# SybilBench

**Track 2 — Developer Tools & Infrastructure, 2026 Bittensor Global Hackathon**

A local, deterministic stress-test toolkit that shows subnet builders how much
reward leaks to Sybil clusters, copycats, and collusion rings under a given
scoring rule — before they deploy anything.

## Why this exists

Every incentive system that pays for participation gets farmed. We run
DigPay, a live points-rewards app in Indonesia (launched 5 Dec 2026, 54
registered / 35 active users at time of writing), and the same abuse shapes
show up there as in subnet design: one operator splitting across many weak
identities, copycats mirroring the best performer, and rings endorsing each
other. SybilBench turns those shapes into a measurable test bench for
Bittensor scoring rules.

**Disclosure (pre-existing project rule):** DigPay is a pre-existing product.
All SybilBench code in this repository is new work built during the
hackathon window (from 15 Dec 2026). No DigPay production code or user data
is included; abuse patterns are modeled generically.

## Honest scope

- This is a **local simulation of scoring mathematics**. It does not connect
  to Bittensor mainnet/testnet, needs no wallet and no TAO, and makes no
  claim about any live subnet's mechanism.
- Reference scoring rules are illustrative, not copies of live mechanisms.
- The adapter interface is the integration point: a subnet builder plugs in
  their own scoring function and measures attacker reward share under it.
  Wiring a rule to live metagraph data is future work, not claimed here.

## Quickstart (Python 3.10+, standard library only)

```bash
PYTHONPATH=src python3 -m sybilbench.cli report
PYTHONPATH=src python3 -m sybilbench.cli sweep
python3 tests/run_tests.py
PYTHONPATH=src python3 examples/custom_rule.py
```

## What the demo shows (seed 42, 40 honest / 20 Sybil / 5 copycat / 5 colluder)

| scoring rule | attacker share | honest share | Gini |
|---|---|---|---|
| naive_linear | 0.2433 | 0.7567 | 0.3391 |
| threshold_0.30 | 0.1616 | 0.8384 | 0.4389 |
| quadratic | 0.2016 | 0.7984 | 0.4987 |
| peer_endorsement | 0.5234 | 0.4766 | 0.1824 |

And in the Sybil-count sweep (40 honest miners), one operator growing from
5 to 80 weak identities takes attacker share from 0.0198 to 0.3124 under
naive linear scoring, stays at 0.0000 under a 0.30 quality floor, and
reaches 0.9272 under the deliberately vulnerable peer-endorsement rule.
The trade-off is explicit: the floor that kills Sybils also excludes honest
newcomers below it — SybilBench makes that cost visible instead of hiding it.

## Plug in your own rule

```python
def my_subnet_rule(miner, quality, population):
    return 0.0 if quality < 0.20 else quality ** 1.5
```

See `examples/custom_rule.py`. A rule is any callable
`(miner, observed_quality, population) -> float`.

## Layout

- `src/sybilbench/sim.py` — population builder, round runner, Sybil sweep
- `src/sybilbench/scoring.py` — adapter interface + 4 reference rules
- `src/sybilbench/cli.py` — `report` and `sweep` commands
- `tests/` — 6 deterministic tests, stdlib runner (no pytest needed)
- `examples/custom_rule.py` — custom scoring rule example

## Roadmap

1. Import scoring rules from a subnet's validator code directly.
2. Optional read-only metagraph snapshot input (public data, no wallet) to
   seed realistic quality distributions.
3. HTML report export for sharing leak measurements with a team.

## License

MIT
