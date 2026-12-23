"""Compare two rolling forecasts over the last 28 days of hourly readings."""
import csv
from datetime import datetime, timedelta, timezone
from pathlib import Path
from statistics import mean


def evaluate(path):
    readings = {}
    duplicates = set()
    missing = 0
    with path.open(encoding="utf-8-sig", newline="") as source:
        for row in csv.DictReader(source):
            if not row["Production"].strip():
                missing += 1
                continue
            hour = datetime.fromisoformat(row["Date and Hour"]).astimezone(timezone.utc)
            key = row["Source"], hour
            if key in readings:
                duplicates.add(key)
            readings[key] = float(row["Production"])

    for key in duplicates:
        del readings[key]
    print(f"Excluded {missing} blanks and {len(duplicates)} ambiguous source-hours")
    end = max(t for _, t in readings)
    cutoff = end - timedelta(days=28)
    print(f"Last reading {end}")
    for source in sorted({s for s, _ in readings}):
        actual = {t: value for (s, t), value in readings.items() if s == source and t > cutoff}
        lags = [timedelta(days=d) for d in (1, 7)]
        times = [t for t in actual if all((source, t - lag) in readings for lag in lags)]
        print(f"{source} paired hours {len(times)}/{len(actual)}")
        if times:
            for lag in lags:
                errors = [abs(actual[t] - readings[source, t - lag]) for t in times]
                print(f"  {lag.days} day lag MAE {mean(errors):.2f}")


if __name__ == "__main__":
    evaluate(Path(__file__).with_name("production.csv"))
