#!/usr/bin/env python3
"""Validate reviewed ratings and calculate evidence coverage and rubric scores."""
import argparse
import json
import sys
from pathlib import Path

DIMENSIONS = {
    "functionality": ("core", "errors", "persistence", "navigation", "stability"),
    "ui": ("hierarchy", "layout", "readability", "consistency", "states"),
    "ux": ("discoverability", "efficiency", "feedback", "accessibility", "responsiveness"),
}


def score_audit(data):
    """Return category scores; use None for coverage below three dimensions."""
    if not isinstance(data, dict) or set(data) != set(DIMENSIONS):
        raise ValueError("Expected exactly functionality, ui and ux categories.")
    summary = {}
    for category, dimension_ids in DIMENSIONS.items():
        dimensions = data[category]
        if not isinstance(dimensions, dict) or set(dimensions) != set(dimension_ids):
            raise ValueError(f"{category}: expected dimensions {', '.join(dimension_ids)}")
        points = []
        for dimension_id in dimension_ids:
            item = dimensions[dimension_id]
            location = f"{category}.{dimension_id}"
            if not isinstance(item, dict) or set(item) != {"rating", "evidence"}:
                raise ValueError(f"{location}: expected rating and evidence.")
            rating = item["rating"]
            if rating is not None and (type(rating) is not int or rating not in (0, 1, 2)):
                raise ValueError(f"{location}: rating must be 0, 1, 2 or null.")
            if not isinstance(item["evidence"], str) or not item["evidence"].strip():
                raise ValueError(f"{location}: evidence or untested reason is required.")
            if rating is not None:
                points.append(rating)
        tested = len(points)
        if tested == 5:
            status, score = "complete", sum(points)
        elif tested >= 3:
            status, score = "provisional", round(sum(points) * 10 / (tested * 2), 1)
        else:
            status, score = "insufficient_evidence", None
        summary[category] = {
            "score_out_of_10": score,
            "tested_dimensions": tested,
            "total_dimensions": 5,
            "status": status,
        }
    return summary


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ratings", type=Path, help="Path to reviewed ratings JSON.")
    args = parser.parse_args()
    try:
        # utf-8-sig also accepts common Windows UTF-8 files with a BOM.
        with args.ratings.open(encoding="utf-8-sig") as stream:
            ratings = json.load(stream)
        summary = score_audit(ratings)
    except (OSError, UnicodeError, ValueError) as exc:
        print(f"Invalid audit: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
