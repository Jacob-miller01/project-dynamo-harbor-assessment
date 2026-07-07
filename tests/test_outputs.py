import json
import re
from collections import Counter
from pathlib import Path

REPORT_PATH = Path("/app/report.json")
LOG_PATH = Path("/app/access.log")


def _reference_stats():
    """Independently recompute the expected stats from the same log the agent saw,
    so nothing here is a hardcoded/copied answer."""
    total = 0
    ips = set()
    paths = Counter()
    with open(LOG_PATH) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            total += 1
            ips.add(line.split()[0])
            m = re.search(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ', line)
            if m:
                paths[m.group(1)] += 1
    top_path = paths.most_common(1)[0][0] if paths else None
    return total, len(ips), top_path


def test_report_exists():
    assert REPORT_PATH.exists(), "no /app/report.json found"


def test_report_is_valid_json_object():
    with open(REPORT_PATH) as f:
        data = json.load(f)
    assert isinstance(data, dict), "report.json must contain a JSON object"


def test_report_has_required_fields():
    with open(REPORT_PATH) as f:
        data = json.load(f)
    for field in ("total_requests", "unique_ips", "top_path"):
        assert field in data, f"report.json missing required field '{field}'"


def test_report_values_correct():
    with open(REPORT_PATH) as f:
        data = json.load(f)
    expected_total, expected_unique_ips, expected_top_path = _reference_stats()
    assert data["total_requests"] == expected_total, (
        f"total_requests: expected {expected_total}, got {data.get('total_requests')}"
    )
    assert data["unique_ips"] == expected_unique_ips, (
        f"unique_ips: expected {expected_unique_ips}, got {data.get('unique_ips')}"
    )
    assert data["top_path"] == expected_top_path, (
        f"top_path: expected {expected_top_path!r}, got {data.get('top_path')!r}"
    )