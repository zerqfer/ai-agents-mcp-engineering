#!/usr/bin/env python3
"""Estimate weekly frontier model quota consumption (%) by workflow profile."""

import argparse

VERBOSITY_MULT = {"low": 0.72, "medium": 1.0, "high": 1.38}
PROFILE_BASE_PCT = {
    "quick-fix": 0.6,
    "feature-build": 2.4,
    "blender-mcp": 4.8,
    "overnight-persistent": 9.5,
}


def main() -> None:
    p = argparse.ArgumentParser(description="Estimate weekly subscription quota usage.")
    p.add_argument("--profile", choices=list(PROFILE_BASE_PCT.keys()), default="feature-build")
    p.add_argument("--tasks-per-week", type=int, default=15)
    p.add_argument("--avg-turns", type=int, default=20, help="Average turns per task (baseline=20)")
    p.add_argument("--verbosity", choices=list(VERBOSITY_MULT.keys()), default="low")
    p.add_argument("--retry-overhead", type=float, default=1.15, help="Multiplier for failed attempts (e.g. 1.15 = 15% retries)")
    args = p.parse_args()

    turn_factor = args.avg_turns / 20.0
    per_task = PROFILE_BASE_PCT[args.profile] * turn_factor * VERBOSITY_MULT[args.verbosity] * args.retry_overhead
    weekly_pct = per_task * args.tasks_per_week
    headroom = max(0.0, 100.0 - weekly_pct)

    print("=== Weekly Quota Estimator ===")
    print(f"Profile:         {args.profile}")
    print(f"Verbosity:       {args.verbosity} ({VERBOSITY_MULT[args.verbosity]:.2f}x)")
    print(f"Per-task burn:   {per_task:.2f}% of weekly limit")
    print(f"Weekly total:    {weekly_pct:.1f}% across {args.tasks_per_week} tasks")
    if weekly_pct > 100.0:
        print(f"Status:          OVER LIMIT by {weekly_pct - 100.0:.1f}% — cut verbosity, trim rules, or route triage to a smaller model.")
    else:
        print(f"Status:          SAFE ({headroom:.1f}% weekly headroom remaining)")


if __name__ == "__main__":
    main()
