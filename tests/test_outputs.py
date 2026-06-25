import json
from pathlib import Path


def _load_report():
    report_path = Path("/app/report.json")
    assert report_path.exists(), "no report.json found"
    return json.loads(report_path.read_text())


def test_report_schema():
    """Criterion 1: report has required keys and types."""
    report = _load_report()
    assert set(report.keys()) == {"total_requests", "unique_ips", "top_path"}
    assert isinstance(report["total_requests"], int)
    assert isinstance(report["unique_ips"], int)
    assert isinstance(report["top_path"], str)


def test_total_requests():
    """Criterion 2: total_requests equals number of non-empty lines."""
    report = _load_report()
    assert report["total_requests"] == 6


def test_unique_ips():
    """Criterion 3: unique_ips equals distinct client IPs."""
    report = _load_report()
    assert report["unique_ips"] == 3


def test_top_path():
    """Criterion 4: top_path equals the most requested path."""
    report = _load_report()
    assert report["top_path"] == "/index.html"
