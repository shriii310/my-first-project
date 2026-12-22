# ServerHealthMonitor

A Python-based system monitoring tool that tracks CPU, memory, disk and network usage, detects resource-related issues, and generates automated health reports.

## Features

- **CPU Monitoring:** Tracks real-time CPU utilization.
- **Memory Monitoring:** Monitors RAM usage and available memory.
- **Disk Monitoring:** Tracks disk utilization and available storage.
- **Network Monitoring:** Records network data sent and received.
- **Automatic Alerts:** Detects high CPU, RAM and disk usage using configurable thresholds.
- **Continuous Monitoring:** Collects system information at regular intervals.
- **CSV Logging:** Automatically stores monitoring records in CSV format.
- **Health Analysis:** Calculates average and maximum resource utilization.
- **Summary Reports:** Generates a text-based server health summary.
- **Unit Testing:** Includes automated tests using Python's unittest framework.

## Technologies Used

- Python
- psutil
- CSV
- pathlib
- unittest
- Git and GitHub

## Project Structure

```text
ServerHealthMonitor/
│
├── monitor.py
├── analyze.py
├── requirements.txt
├── .gitignore
├── README.md
│
├── tests/
│   ├── __init__.py
│   ├── test_monitor.py
│   └── test_analyze.py
│
└── reports/
    ├── health_log.csv
    └── health_summary.txt
```

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/shriii310/my-first-project.git
```

### 2. Navigate to the project directory

```bash
cd my-first-project/ServerHealthMonitor
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

Windows CMD:

```bash
.venv\Scripts\activate.bat
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

## Usage

### Start continuous monitoring

```bash
python monitor.py
```

The application monitors system resources every 5 seconds and saves collected information to:

```text
reports/health_log.csv
```

Press `Ctrl + C` to stop monitoring.

### Generate a health summary

```bash
python analyze.py
```

The analyzer generates:

```text
reports/health_summary.txt
```

The summary includes:
- Total monitoring records
- Average CPU, RAM and disk usage
- Maximum CPU, RAM and disk usage
- Health status counts
- Alert frequency analysis

## Alert Configuration

Default thresholds:

| Resource | Alert Threshold |
|---|---:|
| CPU Usage | Above 80% |
| RAM Usage | Above 80% |
| Disk Usage | Above 90% |

These thresholds can be modified in `monitor.py`.

## Running Unit Tests

Execute:

```bash
python -m unittest discover -s tests -v
```

The test suite verifies:
- System data collection
- High resource usage detection
- CSV report generation
- Missing CSV file handling
- Summary report generation

## Project Objective

The objective of this project is to understand system resource monitoring, automated alerting, CSV-based data logging, report generation and Python testing through practical implementation.

## Author

**Shrived Shivarkar**

GitHub: [shriii310](https://github.com/shriii310)