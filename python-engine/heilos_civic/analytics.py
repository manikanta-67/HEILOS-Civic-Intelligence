"""Pure-Python analytics. Inputs are sequences of dictionaries; no network or storage access."""
from collections import Counter
from datetime import date
from typing import Any, Iterable, Mapping

ALLOWED_STATUS = {"Submitted", "Acknowledged", "In Progress", "Resolved", "Rejected"}
REQUIRED = {"id", "title", "category", "priority", "status", "createdAt"}

class DataValidationError(ValueError):
    """Raised when a civic record is structurally invalid."""

def validate_records(records: Iterable[Mapping[str, Any]]) -> list[dict[str, Any]]:
    """Validate records and return detached dictionaries; invalid data raises a useful error."""
    result: list[dict[str, Any]] = []
    for index, record in enumerate(records):
        missing = REQUIRED.difference(record)
        if missing:
            raise DataValidationError(f"Record {index} is missing: {', '.join(sorted(missing))}")
        if not all(isinstance(record[k], str) and record[k].strip() for k in REQUIRED):
            raise DataValidationError(f"Record {index} has an empty or non-text required field")
        if record["status"] not in ALLOWED_STATUS:
            raise DataValidationError(f"Record {index} has unsupported status: {record['status']}")
        result.append(dict(record))
    return result

def aggregate_by(records: Iterable[Mapping[str, Any]], field: str) -> dict[str, int]:
    """Count records by a field, using 'Unspecified' for missing or blank values."""
    counts = Counter(str(r.get(field) or "Unspecified") for r in records)
    return dict(sorted(counts.items(), key=lambda pair: (-pair[1], pair[0].casefold())))

def calculate_summary(records: Iterable[Mapping[str, Any]]) -> dict[str, int | float]:
    """Return deterministic workload and resolution statistics."""
    rows = list(records)
    total = len(rows)
    resolved = sum(r.get("status") == "Resolved" for r in rows)
    return {"total": total, "open": sum(r.get("status") not in {"Resolved", "Rejected"} for r in rows),
            "resolved": resolved, "rejected": sum(r.get("status") == "Rejected" for r in rows),
            "critical": sum(r.get("priority") == "Critical" for r in rows),
            "resolution_rate": round(resolved / total * 100, 2) if total else 0.0}

def detect_trend(daily_counts: Mapping[str, int]) -> dict[str, Any]:
    """Compare chronological first and second halves; requires ISO dates and nonnegative counts."""
    points = sorted(daily_counts.items())
    for day, count in points:
        date.fromisoformat(day)
        if not isinstance(count, int) or count < 0:
            raise DataValidationError("Daily counts must be nonnegative integers")
    if len(points) < 2:
        return {"direction": "insufficient_data", "change_percent": None, "points": len(points)}
    midpoint = len(points) // 2
    first = sum(v for _, v in points[:midpoint]) / len(points[:midpoint])
    second = sum(v for _, v in points[midpoint:]) / len(points[midpoint:])
    change = ((second - first) / first * 100) if first else (100.0 if second else 0.0)
    direction = "increasing" if change > 0 else "decreasing" if change < 0 else "stable"
    return {"direction": direction, "change_percent": round(change, 2), "points": len(points)}

def insights(records: Iterable[Mapping[str, Any]]) -> list[str]:
    """Generate cautious descriptive insights without causal or predictive claims."""
    rows = list(records)
    if not rows:
        return ["No records are available for analysis."]
    categories = aggregate_by(rows, "category")
    summary = calculate_summary(rows)
    output = [f"{summary['open']} of {summary['total']} reports remain open.",
              f"The observed resolution rate is {summary['resolution_rate']}%."]
    if categories:
        output.append(f"The most frequently reported category is {next(iter(categories))} ({next(iter(categories.values()))} reports).")
    if summary["critical"]:
        output.append(f"{summary['critical']} reports are marked critical and warrant human review.")
    return output
