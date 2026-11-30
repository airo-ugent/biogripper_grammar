"""Qwen throughput bench: thin wrapper around `biogripper qwen bench` (logic in
biogripper/agents/bench.py since Task 15). Levels above the stream cap (24 by default) are clamped.

    python scripts/qwen_bench.py --streams 1,8,24 --tokens 256
"""
import argparse

from biogripper.agents.bench import run_bench


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--streams", default="1,8,24")
    ap.add_argument("--tokens", type=int, default=256)
    ap.add_argument("--phase", default="G0")
    ap.add_argument("--role", default="qwen-bench")
    ap.add_argument("--max-streams", type=int, default=None)
    a = ap.parse_args()
    run_bench([int(n) for n in a.streams.split(",")], a.tokens, a.phase, a.role, a.max_streams)


if __name__ == "__main__":
    main()
