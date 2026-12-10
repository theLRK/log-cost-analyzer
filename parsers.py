import csv


def parse_log(filepath):
    """Read a log file into a list of dicts and count malformed lines."""
    entries = []
    malformed_count = 0

    with open(filepath, "r", encoding="utf-8") as file:
        for raw_line in file:
            line = raw_line.strip()
            if not line:
                continue

            try:
                date, time, level, service, message = line.split(" ", 4)
            except ValueError:
                malformed_count += 1
                continue

            entries.append({
                "date": date,
                "time": time,
                "level": level,
                "service": service,
                "message": message,
            })

    return entries, malformed_count


def parse_billing(filepath):
    """Read a billing CSV file into a list of dicts with numeric cost/budget."""
    rows = []

    with open(filepath, "r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            rows.append({
                "team": row["team"],
                "service": row["service"],
                "month": row["month"],
                "cost": float(row["cost"]),
                "budget": float(row["budget"]),
            })

    return rows
