import psutil
import csv
import time
from pathlib import Path
from datetime import datetime

# Create reports folder
REPORTS_DIR = Path("reports")
REPORTS_DIR.mkdir(parents=True, exist_ok=True)

CSV_FILE = REPORTS_DIR / "health_log.csv"

# Alert thresholds
CPU_THRESHOLD = 80
RAM_THRESHOLD = 80
DISK_THRESHOLD = 90

# CSV column names
HEADERS = [
    "Timestamp",
    "CPU Usage (%)",
    "RAM Usage (%)",
    "Disk Usage (%)",
    "Network Sent (MB)",
    "Network Received (MB)",
    "Health Status",
    "Alerts"
]


def monitor_system():

    # Collect system information
    cpu_usage = psutil.cpu_percent(interval=1)
    ram = psutil.virtual_memory()
    disk = psutil.disk_usage("C:\\")
    network = psutil.net_io_counters()

    # Convert network bytes into MB
    sent_mb = network.bytes_sent / (1024 ** 2)
    received_mb = network.bytes_recv / (1024 ** 2)

    # Check alerts
    alerts = []

    if cpu_usage > CPU_THRESHOLD:
        alerts.append("High CPU usage")

    if ram.percent > RAM_THRESHOLD:
        alerts.append("High RAM usage")

    if disk.percent > DISK_THRESHOLD:
        alerts.append("Low disk space")

    # Determine health status
    health_status = "WARNING" if alerts else "HEALTHY"

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # Display monitoring results
    print("\n========== SERVER HEALTH ==========")
    print(f"Timestamp: {timestamp}")
    print(f"CPU Usage: {cpu_usage}%")
    print(f"RAM Usage: {ram.percent}%")
    print(f"Disk Usage: {disk.percent}%")
    print(f"Network Sent: {sent_mb:.2f} MB")
    print(f"Network Received: {received_mb:.2f} MB")
    print(f"Health Status: {health_status}")

    if alerts:
        print("Alerts:")
        for alert in alerts:
            print(f"- {alert}")
    else:
        print("No alerts. All systems operating normally.")

    print("===================================")

    # Save monitoring data to CSV
    CSV_FILE.parent.mkdir(parents=True, exist_ok=True)

    file_exists = CSV_FILE.exists() and CSV_FILE.stat().st_size > 0

    with open(CSV_FILE, "a", newline="") as file:
        writer = csv.writer(file)

        # Add headers if file is new or empty
        if not file_exists:
            writer.writerow(HEADERS)

        writer.writerow([
            timestamp,
            cpu_usage,
            ram.percent,
            disk.percent,
            round(sent_mb, 2),
            round(received_mb, 2),
            health_status,
            "; ".join(alerts) if alerts else "None"
        ])

    print(f"Data saved to: {CSV_FILE}")


def main():

    print("\nSERVER HEALTH MONITOR STARTED")
    print("Monitoring interval: 5 seconds")
    print("Press CTRL + C to stop monitoring.\n")

    try:
        while True:
            monitor_system()
            time.sleep(4)

    except KeyboardInterrupt:
        print("\nMonitoring stopped by user.")
        print(f"Monitoring report saved at: {CSV_FILE}")


if __name__ == "__main__":
    main()