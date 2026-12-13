#!/usr/bin/env python3
"""Generate deterministic synthetic telemetry for the Beyond VR ML pipeline.

The target is a simulated workload category produced by a transparent heuristic.
It is NOT a measurement or diagnosis of a real person's cognitive state.
"""
import argparse
import csv
import random
from pathlib import Path

FIELDS = ["action_count", "pause_seconds", "error_count", "task_switches", "completion_ratio", "label"]


def make_rows(rows: int, seed: int):
    rng = random.Random(seed)
    result = []
    for _ in range(rows):
        actions = rng.randint(5, 120)
        pauses = round(rng.uniform(0, 240), 2)
        errors = rng.randint(0, 12)
        switches = rng.randint(0, 15)
        completion = round(rng.uniform(0.25, 1.0), 3)
        # A deliberately simple simulator rule, not a validated human model.
        score = (actions / 25) + (pauses / 90) + (errors * 0.9) + (switches * 0.35) - (completion * 2)
        score += rng.gauss(0, 0.45)
        label = 0 if score < 3.0 else (1 if score < 6.0 else 2)
        result.append([actions, pauses, errors, switches, completion, label])
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", default="data/synthetic_tasks.csv")
    parser.add_argument("--rows", type=int, default=5000)
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()
    if args.rows < 30:
        parser.error("--rows must be at least 30")
    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(FIELDS)
        writer.writerows(make_rows(args.rows, args.seed))
    print(f"Wrote {args.rows} synthetic rows to {output}")


if __name__ == "__main__":
    main()
