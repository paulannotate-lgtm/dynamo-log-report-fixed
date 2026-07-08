import json
import re
from collections import Counter
from pathlib import Path


REPORT_PATH = Path("/app/report.json")
LOG_PATH = Path("/app/access.log")


def load_report():
    with REPORT_PATH.open() as f:
        return json.load(f)


def expected_report():
    paths = Counter()
    ips = set()
    total = 0

    for line in LOG_PATH.read_text().splitlines():
        line = line.strip()
        if not line:
            continue
        total += 1
        ips.add(line.split()[0])
        match = re.search(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ', line)
        if match:
            paths[match.group(1)] += 1

    return {
        "total_requests": total,
        "unique_ips": len(ips),
        "top_path": paths.most_common(1)[0][0],
    }


def test_report_is_valid_json_with_required_keys():
    """Verifies criterion 1: /app/report.json is a JSON object with exactly the required keys and field types."""
    report = load_report()
    assert isinstance(report, dict)
    assert set(report) == {"total_requests", "unique_ips", "top_path"}
    assert type(report["total_requests"]) is int
    assert type(report["unique_ips"]) is int
    assert isinstance(report["top_path"], str)


def test_total_requests():
    """Verifies criterion 2: total_requests is the count of non-empty request lines in /app/access.log."""
    assert load_report()["total_requests"] == expected_report()["total_requests"]


def test_unique_ips():
    """Verifies criterion 3: unique_ips is the count of distinct client IP addresses in /app/access.log."""
    assert load_report()["unique_ips"] == expected_report()["unique_ips"]


def test_top_path():
    """Verifies criterion 4: top_path is the most frequently requested path in /app/access.log."""
    assert load_report()["top_path"] == expected_report()["top_path"]
