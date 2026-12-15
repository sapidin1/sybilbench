"""SybilBench — local stress-testing for Bittensor subnet scoring rules."""
from .scoring import REFERENCE_RULES
from .sim import Miner, build_population, run_round, sweep_sybil_count

__version__ = "0.1.0"
__all__ = ["Miner", "build_population", "run_round", "sweep_sybil_count", "REFERENCE_RULES"]
