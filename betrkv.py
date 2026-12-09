"""Zero-dependency § 2 BetrKV catalog & non-allocable cost checker.

Web apps:
  - https://vermieterheld.moersbergerit.de/
  - https://verwalterheld.moersbergerit.de/
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

_DATA = json.loads((Path(__file__).parent / "betrkv.json").read_text(encoding="utf-8"))
ALLOCABLE_CATEGORIES: list[dict[str, Any]] = _DATA["allocable_categories"]
NON_ALLOCABLE_KEYWORDS: list[dict[str, str]] = _DATA["non_allocable_keywords"]
REVIEW_KEYWORDS: list[dict[str, str]] = _DATA["review_keywords"]


def classify_cost_item(name: str) -> dict[str, str | None]:
    """Classify a cost label as 'non_allocable', 'review', or 'allocable_candidate'."""
    low = (name or "").lower()
    for entry in NON_ALLOCABLE_KEYWORDS:
        if entry["keyword"] in low:
            return {"status": "non_allocable", "reason": entry["reason"]}
    for entry in REVIEW_KEYWORDS:
        if entry["keyword"] in low:
            return {"status": "review", "reason": entry["reason"]}
    return {"status": "allocable_candidate", "reason": None}


def is_non_allocable(name: str) -> bool:
    return classify_cost_item(name)["status"] == "non_allocable"


def non_allocable_sum(items: list[dict[str, Any]], include_review: bool = True) -> float:
    """Return total amount of non-allocable (and optionally review-flagged) cost items."""
    total = 0.0
    for item in items or []:
        status = classify_cost_item(str(item.get("name", "")))["status"]
        if status == "non_allocable" or (include_review and status == "review"):
            total += float(item.get("amount", 0.0))
    return round(total, 2)
