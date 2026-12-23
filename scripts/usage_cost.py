"""Estimate a batch cost from DeepSeek usage records, one JSON object per line."""
import argparse
import json
from decimal import Decimal
from pathlib import Path


def amount(value):
    number = Decimal(str(value))
    if not number.is_finite() or number < 0:
        raise ValueError("Expected a finite non-negative price")
    return number


def summarize(lines):
    keys = ("prompt_cache_hit_tokens", "prompt_cache_miss_tokens", "completion_tokens")
    totals = [0, 0, 0]
    count = 0
    for index, line in enumerate(lines, 1):
        if not line.strip():
            continue
        record = json.loads(line)
        usage = record.get("usage", record)
        values = [usage[key] for key in keys]
        if any(type(v) is not int or v < 0 for v in values):
            raise ValueError(f"Invalid token count on line {index}")
        if usage.get("prompt_tokens", sum(values[:2])) != sum(values[:2]):
            raise ValueError(f"Input token breakdown mismatch on line {index}")
        totals = [x + y for x, y in zip(totals, values)]
        count += 1
    if not count:
        raise ValueError("No usage records")
    return count, totals


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path)
    parser.add_argument("--rates", nargs=3, required=True, metavar=("HIT", "MISS", "OUT"),
                        help="prices per million tokens in the same currency")
    args = parser.parse_args()
    count, totals = summarize(args.path.read_text(encoding="utf-8").splitlines())
    hit, miss, out = totals
    cost = sum(amount(p) * t for p, t in zip(args.rates, totals)) / 1_000_000
    ratio = f"{hit/(hit+miss):.2%}" if hit + miss else "N/A"
    print(f"calls={count} hit={hit} miss={miss} output={out} hit_ratio={ratio} cost={cost}")
