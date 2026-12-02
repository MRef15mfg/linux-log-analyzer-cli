import argparse
import csv
import json
import re
from collections import Counter
from pathlib import Path

LOG_PATTERN = re.compile(r'"(?P<method>\w+)\s+(?P<path>\S+)\s+HTTP/[\d.]+"\s+(?P<status>\d{3})')


def parse_log_file(filepath: Path) -> dict:
    status_counts: Counter[str] = Counter()
    error_paths: Counter[str] = Counter()
    total_lines = 0

    with filepath.open("r", encoding="utf-8", errors="ignore") as f:
        for line in f:
            total_lines += 1
            match = LOG_PATTERN.search(line)
            if not match:
                continue
            status = match.group("status")
            path = match.group("path")
            status_counts[status] += 1
            if status.startswith(("4", "5")):
                error_paths[f"{status} {path}"] += 1

    return {
        "total_lines": total_lines,
        "status_breakdown": dict(status_counts),
        "top_errors": dict(error_paths.most_common(5)),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Analyze web server access logs.")
    parser.add_argument("logfile", type=Path, help="Path to access.log file")
    parser.add_argument("--csv", type=Path, help="Optional path to export status summary as CSV")
    args = parser.parse_args()

    if not args.logfile.exists():
        raise FileNotFoundError(f"Log file not found: {args.logfile}")

    report = parse_log_file(args.logfile)
    print(json.dumps(report, indent=2))

    if args.csv:
        with args.csv.open("w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["status_code", "count"])
            for code, count in report["status_breakdown"].items():
                writer.writerow([code, count])


if __name__ == "__main__":
    main()