#!/usr/bin/env python3
"""Compute KCAS V3 dimension, dual, and allocation scores."""

from __future__ import annotations

import argparse
import json
from dataclasses import dataclass


WEIGHTS = {
    "macro": 0.08,
    "industry": 0.12,
    "business": 0.15,
    "knowledge_capital": 0.15,
    "compounding": 0.15,
    "valuation": 0.12,
    "capital_flow": 0.08,
    "sentiment": 0.05,
    "reflexivity": 0.10,
}

LABELS = {
    "macro": "Macro Environment",
    "industry": "Industry Structure & Cycle",
    "business": "Business Quality",
    "knowledge_capital": "Knowledge Capital",
    "compounding": "Compounding Potential",
    "valuation": "Valuation",
    "capital_flow": "Capital Flow",
    "sentiment": "Market Sentiment",
    "reflexivity": "Reflexivity",
}

ASSET_QUALITY_KEYS = ("business", "knowledge_capital", "compounding", "reflexivity")
INVESTMENT_ATTRACTIVENESS_KEYS = ("valuation", "sentiment", "capital_flow", "macro", "industry")
DISPLAY_EPSILON = 1e-9


@dataclass(frozen=True)
class ScoreResult:
    dimension: str
    score: float
    weight: float
    weighted_score: float


def allocation_rating(score: float) -> str:
    if score >= 9.0:
        return "Exceptional Opportunity"
    if score >= 8.0:
        return "High Conviction"
    if score >= 7.0:
        return "Research Further"
    if score >= 6.0:
        return "Watchlist"
    return "Avoid"


def validate_score(name: str, value: float) -> float:
    if not 0 <= value <= 10:
        raise argparse.ArgumentTypeError(f"{name} must be between 0 and 10")
    return value


def average(scores: dict[str, float], keys: tuple[str, ...]) -> float:
    return sum(scores[key] for key in keys) / len(keys)


def calculate(scores: dict[str, float]) -> dict[str, object]:
    rows: list[ScoreResult] = []
    weighted_dimension_score = 0.0
    for key, weight in WEIGHTS.items():
        score = scores[key]
        weighted = score * weight
        rows.append(ScoreResult(LABELS[key], score, weight, weighted))
        weighted_dimension_score += weighted

    asset_quality = average(scores, ASSET_QUALITY_KEYS)
    investment_attractiveness = average(scores, INVESTMENT_ATTRACTIVENESS_KEYS)
    allocation_score = 0.60 * asset_quality + 0.40 * investment_attractiveness

    return {
        "rows": rows,
        "weighted_dimension_score": weighted_dimension_score,
        "asset_quality_score": asset_quality,
        "investment_attractiveness_score": investment_attractiveness,
        "final_allocation_score": allocation_score,
        "decision": allocation_rating(allocation_score),
    }


def markdown_table(rows: list[ScoreResult]) -> str:
    lines = [
        "| Dimension | Score | Weight | Weighted Score |",
        "|---|---:|---:|---:|",
    ]
    for row in rows:
        lines.append(
            f"| {row.dimension} | {row.score:.1f}/10 | {row.weight:.0%} | {row.weighted_score + DISPLAY_EPSILON:.2f} |"
        )
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Calculate KCAS V3 scores.")
    for key, label in LABELS.items():
        parser.add_argument(
            f"--{key.replace('_', '-')}",
            type=float,
            required=True,
            help=f"{label} score, 0-10",
        )
    parser.add_argument("--json", action="store_true", help="Output JSON instead of Markdown.")
    args = parser.parse_args()

    scores = {
        "macro": validate_score("macro", args.macro),
        "industry": validate_score("industry", args.industry),
        "business": validate_score("business", args.business),
        "knowledge_capital": validate_score("knowledge_capital", args.knowledge_capital),
        "compounding": validate_score("compounding", args.compounding),
        "valuation": validate_score("valuation", args.valuation),
        "capital_flow": validate_score("capital_flow", args.capital_flow),
        "sentiment": validate_score("sentiment", args.sentiment),
        "reflexivity": validate_score("reflexivity", args.reflexivity),
    }
    result = calculate(scores)
    rows = result["rows"]

    if args.json:
        print(
            json.dumps(
                {
                    "rows": [
                        {
                            "dimension": row.dimension,
                            "score": row.score,
                            "weight": row.weight,
                            "weighted_score": round(row.weighted_score + DISPLAY_EPSILON, 2),
                        }
                        for row in rows
                    ],
                    "weighted_dimension_score": round(result["weighted_dimension_score"] + DISPLAY_EPSILON, 2),
                    "asset_quality_score": round(result["asset_quality_score"] + DISPLAY_EPSILON, 2),
                    "investment_attractiveness_score": round(
                        result["investment_attractiveness_score"] + DISPLAY_EPSILON, 2
                    ),
                    "final_allocation_score": round(result["final_allocation_score"] + DISPLAY_EPSILON, 2),
                    "decision": result["decision"],
                },
                ensure_ascii=False,
                indent=2,
            )
        )
    else:
        print(markdown_table(rows))
        print()
        print(f"Weighted Dimension Score: {result['weighted_dimension_score'] + DISPLAY_EPSILON:.2f}/10")
        print(f"Asset Quality Score: {result['asset_quality_score'] + DISPLAY_EPSILON:.2f}/10")
        print(
            "Investment Attractiveness Score: "
            f"{result['investment_attractiveness_score'] + DISPLAY_EPSILON:.2f}/10"
        )
        print(f"Final Allocation Score: {result['final_allocation_score'] + DISPLAY_EPSILON:.2f}/10")
        print(f"Decision: {result['decision']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
