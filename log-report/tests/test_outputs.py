"""Verifier for dynamo/log-report.

Recomputes the expected summary directly from /app/access.log and checks
that /app/report.json matches it exactly. One test per instruction.md
success criterion.
"""
import json
import re
from collections import Counter
from pathlib import Path

REPORT_PATH = Path("/app/report.json")
LOG_PATH = Path("/app/access.log")


def _load_report():
    assert REPORT_PATH.exists(), "no report.json found at /app/report.json"
    with open(REPORT_PATH) as f:
        return json.load(f)


def _expected():
    paths, ips, total = Counter(), set(), 0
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
    return total, len(ips), paths.most_common(1)[0][0]


def test_report_is_valid_json():
    """Criterion 1: /app/report.json exists and contains valid JSON."""
    report = _load_report()
    assert isinstance(report, dict), "report.json does not contain a JSON object"


def test_total_requests():
    """Criterion 2: total_requests equals the number of non-empty log lines."""
    report = _load_report()
    expected_total, _, _ = _expected()
    assert report.get("total_requests") == expected_total, (
        f"expected total_requests={expected_total}, got {report.get('total_requests')}"
    )


def test_unique_ips():
    """Criterion 3: unique_ips equals the number of distinct client IPs."""
    report = _load_report()
    _, expected_unique_ips, _ = _expected()
    assert report.get("unique_ips") == expected_unique_ips, (
        f"expected unique_ips={expected_unique_ips}, got {report.get('unique_ips')}"
    )


def test_top_path():
    """Criterion 4: top_path equals the most frequently requested path."""
    report = _load_report()
    _, _, expected_top_path = _expected()
    assert report.get("top_path") == expected_top_path, (
        f"expected top_path={expected_top_path!r}, got {report.get('top_path')!r}"
    )