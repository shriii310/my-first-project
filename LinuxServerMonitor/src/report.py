import csv
from pathlib import Path
from statistics import mean
from datetime import datetime


CSV_FILE = Path("reports/health_log.csv")
SUMMARY_FILE = Path("reports/health_summary.txt")


def analyze_report():

    if not CSV_FILE.exists():
        print("Error: Monitoring CSV file not found.")
        return

    cpu_values = []
    ram_values = []
    disk_values = []

    total_records = 0
    alert_count = 0

    with open(CSV_FILE, "r", newline="") as file:

        reader = csv.DictReader(file)

        for row in reader:

            total_records += 1

            cpu_values.append(float(row["CPU Usage"]))
            ram_values.append(float(row["RAM Usage"]))
            disk_values.append(float(row["Disk Usage"]))

            if row["Alerts"] != "NORMAL":
                alert_count += 1

    if total_records == 0:
        print("No monitoring records available.")
        return

    report = f"""
========== SERVER HEALTH SUMMARY ==========

Generated At: {datetime.now()}

Total Monitoring Records: {total_records}

----------- CPU ANALYSIS -----------
Average CPU Usage: {mean(cpu_values):.2f}%
Maximum CPU Usage: {max(cpu_values):.2f}%

----------- RAM ANALYSIS -----------
Average RAM Usage: {mean(ram_values):.2f}%
Maximum RAM Usage: {max(ram_values):.2f}%

----------- DISK ANALYSIS -----------
Average Disk Usage: {mean(disk_values):.2f}%
Maximum Disk Usage: {max(disk_values):.2f}%

----------- ALERT ANALYSIS -----------
Total Alert Records: {alert_count}

===========================================
"""

    print(report)

    SUMMARY_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(SUMMARY_FILE, "w") as file:
        file.write(report)

    print(f"Summary saved successfully: {SUMMARY_FILE}")


if __name__ == "__main__":
    analyze_report()