"""Summarize one or two per-frame CSV captures; Python 3.8+, standard library only."""
import argparse
import csv
import json
import math
import statistics
import sys
from pathlib import Path


def positive(value):
    number = float(value)
    if not math.isfinite(number) or number <= 0:
        raise ValueError("expected finite number greater than zero")
    return number


def read_capture(path):
    values = []
    with Path(path).open(encoding="utf-8-sig", newline="") as source:
        rows = csv.DictReader(source)
        if not rows.fieldnames or rows.fieldnames.count("frame_ms") != 1:
            raise ValueError(f"{path}: expected exactly one frame_ms column")
        for row in rows:
            try:
                values.append(positive(row["frame_ms"]))
            except (TypeError, ValueError) as exc:
                raise ValueError(f"{path}:{rows.line_num}: invalid frame_ms") from exc
            if len(values) > 1_000_000:
                raise ValueError(f"{path}: exceeds 1,000,000 frames; split by scenario")
    if not values:
        raise ValueError(f"{path}: no frames")
    return values


def nearest_rank(sorted_values, percentile):
    return sorted_values[math.ceil(percentile * len(sorted_values)) - 1]


def summarize(values, target_fps=30.0, stall_ms=50.0):
    ordered = sorted(values)
    n = len(ordered)
    mean = statistics.fmean(ordered)
    budget = 1000.0 / target_fps
    if mean <= 0 or not math.isfinite(mean) or not math.isfinite(1000.0 / mean):
        raise ValueError("frame durations outside representable range")
    if not math.isfinite(budget):
        raise ValueError("target FPS outside representable range")
    slow = sum(x > budget for x in ordered)
    stalls = sum(x > stall_ms for x in ordered)
    return {
        "frames": n,
        "capture_seconds": math.fsum(ordered) / 1000.0,
        "average_fps": 1000.0 / mean,
        "mean_ms": mean,
        "median_ms": statistics.median(ordered),
        "p95_ms": nearest_rank(ordered, 0.95),
        "p99_ms": nearest_rank(ordered, 0.99),
        "max_ms": ordered[-1],
        "budget_ms": budget,
        "frames_over_budget": slow,
        "percent_over_budget": 100.0 * slow / n,
        "stall_threshold_ms": stall_ms,
        "frames_over_stall_threshold": stalls,
        "percent_over_stall_threshold": 100.0 * stalls / n,
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("before", help="CSV with frame_ms column")
    parser.add_argument("after", nargs="?", help="matched candidate CSV")
    parser.add_argument("--target-fps", type=positive, default=30.0)
    parser.add_argument("--stall-ms", type=positive, default=50.0)
    args = parser.parse_args(argv)
    try:
        before = summarize(read_capture(args.before), args.target_fps, args.stall_ms)
        result = {"before": before}
        if args.after:
            after = summarize(read_capture(args.after), args.target_fps, args.stall_ms)
            result["after"] = after
            metrics = ("average_fps", "mean_ms", "median_ms", "p95_ms", "p99_ms",
                       "percent_over_budget", "percent_over_stall_threshold")
            result["after_minus_before"] = {key: after[key] - before[key] for key in metrics}
        print(json.dumps(result, indent=2, allow_nan=False))
        return 0
    except (OSError, ValueError, TypeError, ArithmeticError, csv.Error) as exc:
        print(f"frame_report: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
