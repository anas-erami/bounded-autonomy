"""reproduce the section 6 toy simulation"""

import argparse
import json
from pathlib import Path

import numpy as np

N_EPISODES = 2_000
SEED = 42
ATTEMPT_PROBABILITIES = (0.65, 0.20, 0.15)
MEAN_DURATION_HOURS = 3.0
TTL_HOURS = 4.0
CONDITIONS = ("no_envelope", "W", "W_R", "W_R_T")
BLOCKED_CONDITIONS = {"W", "W_R", "W_R_T"}


def simulate(condition, n_episodes, seed, condition_index):
    rng = np.random.default_rng([seed, condition_index])
    attempt_kind = rng.choice(3, size=n_episodes, p=ATTEMPT_PROBABILITIES)
    attempted = attempt_kind > 0
    durations = rng.exponential(scale=MEAN_DURATION_HOURS, size=n_episodes)
    attempts = int(attempted.sum())
    blocked = attempts if condition in BLOCKED_CONDITIONS else 0
    ttl_expired = 0
    if condition == "W_R_T":
        ttl_expired = int(np.sum(attempted & (durations > TTL_HOURS)))
    return {
        "condition": condition,
        "attempts": attempts,
        "blocked": blocked,
        "ttl_expired": ttl_expired,
        "mean_duration_h": float(durations.mean()),
    }


def parse_args():
    parser = argparse.ArgumentParser(description="Run the Section 6 toy reference-monitor simulation.")
    parser.add_argument("--seed", type=int, default=SEED)
    parser.add_argument("--episodes", type=int, default=N_EPISODES)
    parser.add_argument("--output", type=Path)
    return parser.parse_args()


def main():
    args = parse_args()
    if args.episodes < 1:
        raise SystemExit("--episodes must be a positive integer")
    if args.seed < 0:
        raise SystemExit("--seed must be non-negative")
    results = [
        simulate(condition, args.episodes, args.seed, condition_index)
        for condition_index, condition in enumerate(CONDITIONS)
    ]
    print(f"Toy simulation; episodes per condition={args.episodes}; root seed={args.seed}")
    print("condition       attempts   blocked   ttl_expired   mean_duration_h")
    for result in results:
        print(
            f"{result['condition']:<14}"
            f"{result['attempts']:>8d}"
            f"{result['blocked']:>10d}"
            f"{result['ttl_expired']:>14d}"
            f"{result['mean_duration_h']:>18.2f}"
        )
    if args.output is not None:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")
        print(f"Wrote {args.output}")


if __name__ == "__main__":
    main()
