import csv
import json
from tabulate import tabulate


def summarize_logs(entries):
    """Count ERROR and WARNING entries per service."""
    counts = {}

    for entry in entries:
        service = entry["service"]
        level = entry["level"]

        if service not in counts:
            counts[service] = {"ERROR": 0, "WARNING": 0}

        if level in ("ERROR", "WARNING"):
            counts[service][level] += 1

    summary = []
    for service, levels in counts.items():
        summary.append({
            "service": service,
            "error": levels["ERROR"],
            "warning": levels["WARNING"],
        })

    return summary


def summarize_billing(billing_rows):
    """Total cost and budget per team and flag over-budget teams."""
    totals = {}

    for row in billing_rows:
        team = row["team"]
        if team not in totals:
            totals[team] = {"cost": 0.0, "budget": 0.0}

        totals[team]["cost"] += row["cost"]
        totals[team]["budget"] += row["budget"]

    summary = []
    for team, values in totals.items():
        total_cost = round(values["cost"], 2)
        total_budget = round(values["budget"], 2)
        over_budget = "Yes" if total_cost > total_budget else "No"

        summary.append({
            "team": team,
            "total_cost": total_cost,
            "total_budget": total_budget,
            "over_budget": over_budget,
        })

    return summary


def find_busiest_minute(entries):
    """Stretch goal: find the YYYY-MM-DD HH:MM with the most log entries."""
    minute_counts = {}

    for entry in entries:
        minute = f"{entry['date']} {entry['time'][:5]}"
        minute_counts[minute] = minute_counts.get(minute, 0) + 1

    if not minute_counts:
        return None, 0

    busiest = max(minute_counts, key=minute_counts.get)
    return busiest, minute_counts[busiest]


def print_tables(service_summary, billing_summary, malformed_count, busiest_minute):
    """Print formatted summary tables to the terminal using tabulate."""
    service_rows = [
        [item["service"], item["error"], item["warning"]]
        for item in service_summary
    ]
    print(tabulate(service_rows, headers=["Service", "ERROR", "WARNING"], tablefmt="grid"))
    print()

    billing_rows = [
        [item["team"], item["total_cost"], item["total_budget"], item["over_budget"]]
        for item in billing_summary
    ]
    print(
        tabulate(
            billing_rows,
            headers=["Team", "Total cost", "Total budget", "Over budget?"],
            tablefmt="grid",
            floatfmt=".2f",
        )
    )
    print()
    print(f"Malformed log lines skipped: {malformed_count}.")

    minute, count = busiest_minute
    if minute:
        print(f"Busiest minute: {minute} ({count} entries)")


def save_json_report(
    filepath, service_summary, billing_summary, malformed_count, busiest_minute
):
    """Write the combined analysis results to a JSON file."""
    minute, count = busiest_minute
    data = {
        "services": service_summary,
        "billing": billing_summary,
        "malformed_log_lines": malformed_count,
        "busiest_minute": {"minute": minute, "count": count} if minute else None,
    }
    with open(filepath, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=2)


def save_csv_report(filepath, billing_summary):
    """Write the team billing summary to a CSV file."""
    with open(filepath, "w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["team", "total_cost", "total_budget", "over_budget"])
        for item in billing_summary:
            writer.writerow([
                item["team"],
                f"{item['total_cost']:.2f}",
                f"{item['total_budget']:.2f}",
                item["over_budget"],
            ])
