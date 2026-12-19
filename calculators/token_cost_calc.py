#!/usr/bin/env python3
"""Compute multi-turn AI agent cost with quadratic context growth and prompt caching."""

import argparse


def simulate_cost(
    turns: int,
    system_tokens: int,
    avg_tool_tokens: int,
    avg_output_tokens: int,
    input_price_per_m: float,
    cached_price_per_m: float,
    output_price_per_m: float,
    cache_hit_rate: float,
) -> dict:
    total_fresh_in = 0
    total_cached_in = 0
    total_out = 0
    history = 0

    for turn in range(1, turns + 1):
        prompt_tokens = system_tokens + history
        if turn == 1:
            cached = 0
            fresh = prompt_tokens
        else:
            cached = int(prompt_tokens * cache_hit_rate)
            fresh = prompt_tokens - cached

        total_cached_in += cached
        total_fresh_in += fresh
        total_out += avg_output_tokens
        history += avg_tool_tokens + avg_output_tokens

    cost_fresh = (total_fresh_in / 1_000_000) * input_price_per_m
    cost_cached = (total_cached_in / 1_000_000) * cached_price_per_m
    cost_out = (total_out / 1_000_000) * output_price_per_m
    total_cost = cost_fresh + cost_cached + cost_out

    return {
        "turns": turns,
        "final_context_tokens": system_tokens + history,
        "total_fresh_input": total_fresh_in,
        "total_cached_input": total_cached_in,
        "total_output": total_out,
        "cost_usd": total_cost,
        "cost_no_cache_usd": ((total_fresh_in + total_cached_in) / 1_000_000) * input_price_per_m + cost_out,
    }


def main() -> None:
    p = argparse.ArgumentParser(description="Multi-turn agent token cost calculator.")
    p.add_argument("--turns", type=int, default=20)
    p.add_argument("--system-tokens", type=int, default=4000)
    p.add_argument("--avg-tool-tokens", type=int, default=2000)
    p.add_argument("--avg-output-tokens", type=int, default=450)
    p.add_argument("--input-price", type=float, default=3.00, help="$ per 1M uncached input tokens")
    p.add_argument("--cached-price", type=float, default=0.30, help="$ per 1M cached input tokens")
    p.add_argument("--output-price", type=float, default=15.00, help="$ per 1M output tokens")
    p.add_argument("--cache-hit", type=float, default=0.80, help="Fraction of prior context served from cache (0..1)")
    args = p.parse_args()

    res = simulate_cost(
        turns=args.turns,
        system_tokens=args.system_tokens,
        avg_tool_tokens=args.avg_tool_tokens,
        avg_output_tokens=args.avg_output_tokens,
        input_price_per_m=args.input_price,
        cached_price_per_m=args.cached_price,
        output_price_per_m=args.output_price,
        cache_hit_rate=args.cache_hit,
    )
    savings = res["cost_no_cache_usd"] - res["cost_usd"]
    print("=== Agent Run Token Cost ===")
    print(f"Turns:               {res['turns']}")
    print(f"Final context size:  {res['final_context_tokens']:,} tokens")
    print(f"Cumulative fresh in: {res['total_fresh_input']:,} tokens")
    print(f"Cumulative cache in: {res['total_cached_input']:,} tokens")
    print(f"Cumulative output:   {res['total_output']:,} tokens")
    print(f"Cost WITH cache:     ${res['cost_usd']:.4f}")
    print(f"Cost WITHOUT cache:  ${res['cost_no_cache_usd']:.4f} (cache saves ${savings:.4f})")


if __name__ == "__main__":
    main()
