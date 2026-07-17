import json
from pathlib import Path

REPORT = Path("/app/report.json")


def _load():
    return json.loads(REPORT.read_text())


def test_report_exists():
    """instruction.md: 'write a JSON summary to /app/report.json' — the report file must exist."""
    assert REPORT.exists(), "no /app/report.json found"


def test_report_is_valid_json_object():
    """instruction.md: 'The report must be a single JSON object' — content must parse as a JSON object, not a list/scalar."""
    assert isinstance(_load(), dict), "report.json is not a JSON object"


def test_required_keys_present():
    """instruction.md: 'with exactly these keys: total_requests, unique_ips, top_path' — no missing or extra keys."""
    assert set(_load().keys()) == {"total_requests", "unique_ips", "top_path"}


def test_total_requests_correct():
    """instruction.md: 'total_requests: integer, the number of non-empty log lines' — ground truth is 6."""
    assert _load()["total_requests"] == 6


def test_unique_ips_correct():
    """instruction.md: 'unique_ips: integer, the count of distinct client IP addresses (first field)' — ground truth is 3."""
    assert _load()["unique_ips"] == 3


def test_top_path_correct():
    """instruction.md: 'top_path: string, the request path that appears most often' — ground truth is '/index.html'."""
    assert _load()["top_path"] == "/index.html"