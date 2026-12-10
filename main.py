import sys
from parsers import parse_billing, parse_log
from report import (
    find_busiest_minute,
    print_tables,
    save_csv_report,
    save_json_report,
    summarize_billing,
    summarize_logs,
)


def main():
    if len(sys.argv) != 3:
        print("Usage: python main.py <log_file> <billing_csv>")
        sys.exit(1)

    log_path = sys.argv[1]
    billing_path = sys.argv[2]

    try:
        entries, malformed_count = parse_log(log_path)
        billing_rows = parse_billing(billing_path)
    except FileNotFoundError as exc:
        print(f"Error: Input file not found: {exc.filename}")
        sys.exit(1)

    service_summary = summarize_logs(entries)
    billing_summary = summarize_billing(billing_rows)
    busiest_minute = find_busiest_minute(entries)

    print_tables(service_summary, billing_summary, malformed_count, busiest_minute)
    save_json_report(
        "report.json", service_summary, billing_summary, malformed_count, busiest_minute
    )
    save_csv_report("report.csv", billing_summary)


if __name__ == "__main__":
    main()
