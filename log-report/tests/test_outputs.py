import json
import re
from collections import Counter
from pathlib import Path

REPORT_PATH = Path("/app/report.json")
LOG_PATH = Path("/app/access.log")


def _expected_counts() -> tuple[int, int, str]:
    paths, ips, total = Counter(), set(), 0
    with LOG_PATH.open() as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            total += 1
            ips.add(line.split()[0])
            match = re.search(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ', line)
            if match:
                paths[match.group(1)] += 1
    return total, len(ips), paths.most_common(1)[0][0]


def test_report_exists_and_contains_valid_json():
    """Success criterion 1: /app/report.json exists and contains valid JSON."""
    assert REPORT_PATH.exists(), "report.json not found"
    with REPORT_PATH.open() as f:
        json.load(f)


def test_total_requests_matches_log():
    """Success criterion 2: total_requests equals the number of non-empty lines in /app/access.log."""
    with REPORT_PATH.open() as f:
        report = json.load(f)
    expected_total, _, _ = _expected_counts()
    assert report["total_requests"] == expected_total


def test_unique_ips_matches_log():
    """Success criterion 3: unique_ips equals the number of distinct client IPs in the log."""
    with REPORT_PATH.open() as f:
        report = json.load(f)
    _, expected_unique_ips, _ = _expected_counts()
    assert report["unique_ips"] == expected_unique_ips


def test_top_path_matches_log():
    """Success criterion 4: top_path equals the most frequently requested path in the log."""
    with REPORT_PATH.open() as f:
        report = json.load(f)
    _, _, expected_top_path = _expected_counts()
    assert report["top_path"] == expected_top_path
