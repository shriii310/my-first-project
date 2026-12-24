import psutil
import time
import csv
from pathlib import Path
from datetime import datetime


REPORT_FILE = Path("reports/health_log.csv")


def get_system_metrics():

    # CPU usage
    cpu_usage = psutil.cpu_percent(interval=1)

    # RAM usage
    memory = psutil.virtual_memory()
    ram_usage = memory.percent
    total_ram = memory.total / (1024 ** 3)
    available_ram = memory.available / (1024 ** 3)

    # Disk usage
    disk = psutil.disk_usage("/")
    disk_usage = disk.percent

    # Network information
    network = psutil.net_io_counters()
    bytes_sent = network.bytes_sent / (1024 ** 2)
    bytes_received = network.bytes_recv / (1024 ** 2)

    return {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "cpu": cpu_usage,
        "ram": ram_usage,
        "total_ram": total_ram,
        "available_ram": available_ram,
        "disk": disk_usage,
        "network_sent": bytes_sent,
        "network_received": bytes_received
    }


def check_alerts(metrics):

    alerts = []

    if metrics["cpu"] > 80:
        alerts.append("HIGH CPU USAGE")

    if metrics["ram"] > 80:
        alerts.append("HIGH RAM USAGE")

    if metrics["disk"] > 90:
        alerts.append("HIGH DISK USAGE")

    return alerts


def save_to_csv(metrics, alerts):

    REPORT_FILE.parent.mkdir(parents=True, exist_ok=True)

    file_exists = REPORT_FILE.exists()

    with open(REPORT_FILE, "a", newline="") as file:

        writer = csv.writer(file)

        if not file_exists:
            writer.writerow([
                "Timestamp",
                "CPU Usage",
                "RAM Usage",
                "Disk Usage",
                "Total RAM GB",
                "Available RAM GB",
                "Network Sent MB",
                "Network Received MB",
                "Alerts"
            ])

        writer.writerow([
            metrics["timestamp"],
            metrics["cpu"],
            metrics["ram"],
            metrics["disk"],
            round(metrics["total_ram"], 2),
            round(metrics["available_ram"], 2),
            round(metrics["network_sent"], 2),
            round(metrics["network_received"], 2),
            ", ".join(alerts) if alerts else "NORMAL"
        ])


def display_metrics(metrics, alerts):

    print("\n========== LINUX SERVER MONITOR ==========")

    print(f"Timestamp: {metrics['timestamp']}")
    print(f"CPU Usage: {metrics['cpu']}%")
    print(f"RAM Usage: {metrics['ram']}%")
    print(f"Total RAM: {metrics['total_ram']:.2f} GB")
    print(f"Available RAM: {metrics['available_ram']:.2f} GB")
    print(f"Disk Usage: {metrics['disk']}%")
    print(f"Network Sent: {metrics['network_sent']:.2f} MB")
    print(f"Network Received: {metrics['network_received']:.2f} MB")

    print("\n----- RESOURCE ALERTS -----")

    if alerts:
        for alert in alerts:
            print(f"WARNING: {alert}")
    else:
        print("STATUS: All resources are operating normally.")

    print("------------------------------------------")
    print(f"CSV Report: {REPORT_FILE}")
    print("==========================================\n")


if __name__ == "__main__":

    print("Starting Linux Server Monitor...")

    try:

        while True:

            system_data = get_system_metrics()

            alerts = check_alerts(system_data)

            save_to_csv(system_data, alerts)

            display_metrics(system_data, alerts)

            time.sleep(5)

    except KeyboardInterrupt:

        print("\nMonitoring stopped by user.")