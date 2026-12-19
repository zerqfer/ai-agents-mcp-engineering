#!/usr/bin/env python3
"""Simulate turn-by-turn context fill and show when compaction or truncation triggers."""

import argparse


def main() -> None:
    p = argparse.ArgumentParser(description="Simulate context window fill across agent turns.")
    p.add_argument("--window", type=int, default=200_000, help="Max model context window in tokens")
    p.add_argument("--system", type=int, default=5_000, help="System prompt + tool schemas")
    p.add_argument("--turns", type=int, default=30)
    p.add_argument("--tool-output", type=int, default=3_500, help="Avg tokens per tool observation")
    p.add_argument("--assistant-out", type=int, default=500, help="Avg tokens per assistant step")
    p.add_argument("--compact-at", type=float, default=0.60, help="Compaction threshold fraction (0..1)")
    p.add_argument("--compact-keep", type=float, default=0.25, help="Fraction of history retained after compaction")
    args = p.parse_args()

    used = args.system
    compactions = 0
    threshold = int(args.window * args.compact_at)

    print(f"=== Context Budget Simulation (window={args.window:,}, compact_at={threshold:,}) ===")
    for t in range(1, args.turns + 1):
        used += args.tool_output + args.assistant_out
        pct = (used / args.window) * 100.0
        note = ""
        if used >= threshold:
            compactions += 1
            history = used - args.system
            used = args.system + int(history * args.compact_keep)
            note = f"  <-- COMPACT #{compactions} -> {used:,} ({used / args.window * 100:.1f}%)"
        if t in (1, 5, 10, 15, 20, 25, args.turns) or note:
            print(f"Turn {t:02d}: {used:>7,} tokens ({pct:5.1f}%){note}")

    print(f"Summary: {args.turns} turns completed with {compactions} compaction event(s). Final fill: {used:,} tokens.")


if __name__ == "__main__":
    main()
