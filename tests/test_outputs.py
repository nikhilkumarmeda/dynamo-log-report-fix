import json
from pathlib import Path

REPORT = Path("/app/report.json")


def _load():
    return json.loads(REPORT.read_text())


def test_report_is_json_object():
    """Criterion 1: /app/report.json exists and parses as a single JSON object."""
    assert REPORT.exists(), "no /app/report.json found"
    data = json.loads(REPORT.read_text())
    assert isinstance(data, dict), "report.json must be a JSON object"


def test_total_requests():
    """Criterion 2: total_requests is the integer count of request lines (6)."""
    data = _load()
    assert isinstance(data.get("total_requests"), int), "total_requests must be an integer"
    assert data["total_requests"] == 6


def test_unique_ips():
    """Criterion 3: unique_ips is the integer count of distinct client IPs (3)."""
    data = _load()
    assert isinstance(data.get("unique_ips"), int), "unique_ips must be an integer"
    assert data["unique_ips"] == 3


def test_top_path():
    """Criterion 4: top_path is the most-requested path (/index.html)."""
    data = _load()
    assert isinstance(data.get("top_path"), str), "top_path must be a string"
    assert data["top_path"] == "/index.html"
