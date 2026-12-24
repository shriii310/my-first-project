# Linux Server Monitor

An automated Linux server monitoring and alert system built using Python, psutil, and Docker.

The application collects system resource metrics, detects threshold violations, generates alerts, and stores monitoring data in CSV reports. It can run continuously inside a Docker container.

## Features

- Real-time CPU usage monitoring
- RAM usage monitoring
- Linux disk usage monitoring
- Network traffic counters
- Threshold-based resource alerts
- Continuous monitoring at 5-second intervals
- Automatic CSV logging
- Server health summary generation
- Docker containerization
- Background container execution
- Automated unit testing

## Technologies Used

- Python 3.12
- Linux (Ubuntu 24.04 / WSL2)
- Docker
- psutil
- CSV
- unittest

## Project Structure

```text
LinuxServerMonitor/
│
├── src/
│   ├── monitor.py
│   └── report.py
│
├── tests/
│   └── test_monitor.py
│
├── reports/
│   └── .gitkeep
│
├── Dockerfile
├── .dockerignore
├── .gitignore
├── requirements.txt
└── README.md
```

## Alert Thresholds

| Resource | Alert Condition |
|---|---|
| CPU | Above 80% |
| RAM | Above 80% |
| Disk | Above 90% |

## Installation

Clone the repository:

```bash
git clone https://github.com/shriii310/my-first-project.git
```

Navigate to the project:

```bash
cd my-first-project/LinuxServerMonitor
```

Create a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Monitor

```bash
python src/monitor.py
```

Stop monitoring using `Ctrl + C`.

## Generate Health Summary

```bash
python src/report.py
```

The generated summary is saved to:

```text
reports/health_summary.txt
```

## Run Automated Tests

```bash
python3 -m unittest discover -s tests -v
```

All five implemented unit tests pass.

## Run with Docker

Build the Docker image:

```bash
docker build -t linux-server-monitor .
```

Start the monitoring container in the background:

```bash
docker run -d --name linux-monitor \
-v "$(pwd)/reports:/app/reports" \
linux-server-monitor
```

View running containers:

```bash
docker ps
```

View container logs:

```bash
docker logs --tail 15 linux-monitor
```

Stop the container:

```bash
docker stop linux-monitor
```

Restart the container:

```bash
docker start linux-monitor
```

Remove the container:

```bash
docker rm -f linux-monitor
```

## Important Notes

- The application monitors the Linux environment visible to the Python process.
- When running inside Docker, reported resource metrics reflect the container-visible environment, not necessarily the complete physical host.
- Network counters are collected using psutil and may differ inside a container.
- Monitoring reports are generated locally and excluded from Git tracking.

## Project Objective

The objective of this project is to demonstrate practical experience with Linux system monitoring, Python automation, resource management, Docker containerization, and automated testing.

## Author

**Shrived Gajanan Shivarkar**

GitHub: https://github.com/shriii310