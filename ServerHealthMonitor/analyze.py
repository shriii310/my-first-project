import csv
from pathlib import Path
from collections import Counter
from datetime import datetime

# CSV report location
CSV_FILE = Path("reports/health_log.csv")

# Summary report location
SUMMARY_FILE = Path("reports/health_summary.txt")


def analyze_health():

    if not CSV_FILE.exists():
        print("ERROR: Health log not found. Run monitor.py first.")
        return

    cpu_values = []
    ram_values = []
    disk_values = []

    health_counts = Counter()
    alert_counts = Counter()

    with open(CSV_FILE, "r", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            try:
                cpu_values.append(float(row["CPU Usage (%)"]))
                ram_values.append(float(row["RAM Usage (%)"]))
                disk_values.append(float(row["Disk Usage (%)"]))

                health_counts[row["Health Status"]] += 1

                alerts = row["Alerts"]

                if alerts and alerts != "None":
                    for alert in alerts.split(";"):
                        alert_counts[alert.strip()] += 1

            except (ValueError, KeyError):
                print("Skipping an invalid CSV record.")

    if not cpu_values:
        print("No valid monitoring records found.")
        return

    # Calculate statistics
    total_records = len(cpu_values)

    avg_cpu = sum(cpu_values) / total_records
    avg_ram = sum(ram_values) / total_records
    avg_disk = sum(disk_values) / total_records

    max_cpu = max(cpu_values)
    max_ram = max(ram_values)
    max_disk = max(disk_values)

    # Generate summary
    summary = []

    summary.append("=" * 45)
    summary.append("       SERVER HEALTH SUMMARY REPORT")
    summary.append("=" * 45)

    summary.append(f"Generated At: {datetime.now()}")
    summary.append(f"Total Monitoring Records: {total_records}")

    summary.append("\n----- AVERAGE RESOURCE USAGE -----")
    summary.append(f"Average CPU Usage: {avg_cpu:.2f}%")
    summary.append(f"Average RAM Usage: {avg_ram:.2f}%")
    summary.append(f"Average Disk Usage: {avg_disk:.2f}%")

    summary.append("\n----- MAXIMUM RESOURCE USAGE -----")
    summary.append(f"Maximum CPU Usage: {max_cpu:.2f}%")
    summary.append(f"Maximum RAM Usage: {max_ram:.2f}%")
    summary.append(f"Maximum Disk Usage: {max_disk:.2f}%")

    summary.append("\n----- HEALTH STATUS COUNTS -----")
    for status, count in health_counts.items():
        summary.append(f"{status}: {count}")

    summary.append("\n----- ALERT ANALYSIS -----")

    if alert_counts:
        for alert, count in alert_counts.most_common():
            summary.append(f"{alert}: {count} occurrences")
    else:
        summary.append("No alerts recorded.")

    summary.append("\n" + "=" * 45)

    report_text = "\n".join(summary)

    # Display report
    print("\n" + report_text)

    # Save report
    SUMMARY_FILE.parent.mkdir(exist_ok=True)
    SUMMARY_FILE.write_text(report_text, encoding="utf-8")

    print(f"\nSummary saved successfully: {SUMMARY_FILE}")


if __name__ == "__main__":
    analyze_health()