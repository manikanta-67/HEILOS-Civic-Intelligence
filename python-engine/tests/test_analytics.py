import pytest
from heilos_civic.analytics import aggregate_by, calculate_summary, detect_trend, insights, validate_records, DataValidationError

def row(id="1", status="Submitted", priority="Low", category="Roads"):
    return {"id": id, "title": "Road issue", "category": category, "priority": priority, "status": status, "createdAt": "2026-12-01T00:00:00Z"}

def test_summary_and_empty_input():
    assert calculate_summary([])["resolution_rate"] == 0.0
    result = calculate_summary([row(), row("2", "Resolved", "Critical")])
    assert result == {"total": 2, "open": 1, "resolved": 1, "rejected": 0, "critical": 1, "resolution_rate": 50.0}

def test_aggregate_is_sorted_and_counts_missing():
    assert aggregate_by([row(category="Water"), row(category="Roads"), row(category="Roads")], "category") == {"Roads": 2, "Water": 1}
    assert aggregate_by([{}], "department") == {"Unspecified": 1}

def test_validation_rejects_missing_and_invalid_status():
    with pytest.raises(DataValidationError): validate_records([{}])
    bad = row(); bad["status"] = "Unknown"
    with pytest.raises(DataValidationError): validate_records([bad])

def test_trend_and_small_sample():
    assert detect_trend({"2026-01-01": 2})["direction"] == "insufficient_data"
    assert detect_trend({"2026-01-01": 1, "2026-01-02": 3})["direction"] == "increasing"

def test_trend_rejects_bad_date():
    with pytest.raises(ValueError): detect_trend({"not-a-date": 2, "2026-01-02": 3})

def test_insights_are_empty_safe():
    assert "No records" in insights([])[0]
    assert any("critical" in line for line in insights([row(priority="Critical")]))
