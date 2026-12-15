import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from sybilbench.scoring import REFERENCE_RULES, naive_linear, threshold_gate
from sybilbench.sim import build_population, fingerprint, run_round, sweep_sybil_count


def test_rewards_sum_to_one():
    miners = build_population()
    for rule in REFERENCE_RULES.values():
        r = run_round(miners, rule)
        assert abs(sum(r.rewards.values()) - 1.0) < 1e-9


def test_deterministic_same_seed():
    a, b = build_population(seed=7), build_population(seed=7)
    assert fingerprint(a) == fingerprint(b)
    assert run_round(a, naive_linear).attacker_share == run_round(b, naive_linear).attacker_share


def test_threshold_gate_cuts_sybil_share():
    miners = build_population(n_copycat=0, n_colluder=0)
    naive = run_round(miners, naive_linear).attacker_share
    gated = run_round(miners, threshold_gate(0.30)).attacker_share
    assert gated < naive
    assert gated == 0.0  # all sybil quality <= 0.25 in this population


def test_sybil_share_grows_with_count_under_naive():
    rows = sweep_sybil_count(naive_linear, counts=(0, 10, 40))
    shares = [share for _, share, _ in rows]
    assert shares[0] == 0.0
    assert shares[1] < shares[2]


def test_peer_endorsement_rewards_colluders_more_than_naive():
    miners = build_population(n_sybil=0, n_copycat=0)
    naive = run_round(miners, naive_linear).attacker_share
    peer = run_round(miners, REFERENCE_RULES["peer_endorsement"]).attacker_share
    assert peer > naive


def test_copycat_gets_reward_under_naive():
    miners = build_population(n_sybil=0, n_colluder=0, n_copycat=3)
    r = run_round(miners, naive_linear)
    assert r.attacker_share > 0
