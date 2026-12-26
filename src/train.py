"""Simulate a Slackformer training run ('Just one more map before homework')."""

from __future__ import annotations

import argparse
import random
import time

if __package__:
    from .slackformer import Slackformer, resolve_game_heads
else:
    from slackformer import Slackformer, resolve_game_heads


def main() -> None:
    parser = argparse.ArgumentParser(description="Run Slackformer / Moyuformer training simulation.")
    parser.add_argument("--epochs", type=int, default=3, help="Number of 'just one more chart' epochs.")
    parser.add_argument("--ddl-hours", type=float, default=18.0, help="Hours remaining until assignment DDL.")
    parser.add_argument("--games", nargs="+", default=["phigros", "arcaea", "osu", "mania"], help="Active rhythm game heads.")
    parser.add_argument("--fast", action="store_true", help="Skip dramatic sleep delays.")
    parser.add_argument("--seed", type=int, default=404, help="Random seed.")
    args = parser.parse_args()
    if args.epochs < 0:
        parser.error("--epochs must be non-negative")
    try:
        active = resolve_game_heads(args.games)
    except ValueError as exc:
        parser.error(str(exc))

    game_keys = [key for key, _ in active]
    active_heads = [head for _, head in active]

    random.seed(args.seed)
    model = Slackformer(d_k=512.0, textbook_dropout=0.95)

    print("=" * 72)
    print("Slackformer v1.0 | Optimizer: Adam (Actually Doing Anything Minus homework)")
    print(f"Textbook Dropout: {model.textbook_dropout:.2f} | Hours to DDL: {args.ddl_hours:.1f}h")
    print("=" * 72)

    weights = model.compute_attention(hours_to_ddl=args.ddl_hours, games=game_keys)
    print("[Attention Weights]", " | ".join(f"{k}: {v*100:.2f}%" for k, v in weights.items()))
    print()

    elapsed_hours = 0.0
    for epoch in range(1, args.epochs + 1):
        head = active_heads[(epoch - 1) % len(active_heads)]
        acc, _, msg = model.warmup_step(head)
        elapsed_hours += random.uniform(0.9, 1.4)
        print(
            f"Epoch {epoch}/{args.epochs} [{head.name:10s}] | "
            f"Elapsed: {elapsed_hours:.1f}h | HW Loss: NaN | HW Progress: 0.0% | "
            f"Acc: {acc:.2f}% | {msg}"
        )
        if not args.fast:
            time.sleep(0.25)

    print("\nTraining finished (Halting condition never met).")
    print("Saved unsubmitted assignment to: homework/homework_final_v2_really_final.pdf (0 bytes)")


if __name__ == "__main__":
    main()
