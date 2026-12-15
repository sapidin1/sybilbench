"""Stdlib-only test runner: python3 tests/run_tests.py (no pytest needed)."""
import os
import sys
import traceback

sys.path.insert(0, os.path.dirname(__file__))
import test_sybilbench as t

if __name__ == "__main__":
    names = [n for n in dir(t) if n.startswith("test_")]
    failed = 0
    for name in sorted(names):
        try:
            getattr(t, name)()
            print(f"PASS {name}")
        except Exception:
            failed += 1
            print(f"FAIL {name}")
            traceback.print_exc()
    print(f"\n{len(names) - failed}/{len(names)} tests passed")
    sys.exit(1 if failed else 0)
