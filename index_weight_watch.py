#!/usr/bin/env python3
"""Flag index constituents whose weight moved beyond a threshold.

First-breach-only alerting: a symbol alerts once when it crosses the
threshold, stays quiet while beyond it, and resets when back in range.
"""
import argparse
import json
import os
import sys


def load_json(path, default):
    if not os.path.exists(path):
        return default
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--snapshot", required=True,
                        help="JSON list of {symbol, weight} objects")
    parser.add_argument("--threshold", type=float, default=3.0,
                        help="relative weight change %% that triggers an alert")
    parser.add_argument("--state", default="watch_state.json")
    args = parser.parse_args()

    current = {row["symbol"]: float(row["weight"])
               for row in load_json(args.snapshot, [])}
    state = load_json(args.state, {})
    previous = state.get("weights", {})
    breached = set(state.get("breached", []))

    alerts = []
    for symbol, weight in sorted(current.items()):
        old = previous.get(symbol)
        if old is None or old == 0:
            continue
        change = (weight - old) / old * 100.0
        if abs(change) >= args.threshold:
            if symbol not in breached:
                alerts.append((symbol, old, weight, change))
                breached.add(symbol)
        else:
            breached.discard(symbol)

    for symbol, old, weight, change in alerts:
        print(f"ALERT {symbol}: weight {old:.3f}% -> {weight:.3f}% "
              f"({change:+.2f}% relative)")

    with open(args.state, "w", encoding="utf-8") as fh:
        json.dump({"weights": current, "breached": sorted(breached)},
                  fh, indent=2)
    return 0


if __name__ == "__main__":
    sys.exit(main())
