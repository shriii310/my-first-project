# 🔍 LogLens — Python-Based Log Analysis & Security Detection

LogLens is a Python-based log analysis tool that processes server logs, identifies suspicious activity, detects repeated failed login attempts, and generates CSV reports.

The project demonstrates practical Python programming, log parsing, data analysis, and basic security monitoring concepts.

## 🚀 Features

- **Log Parsing:** Extracts IP addresses, timestamps, HTTP requests, and status codes.
- **HTTP Status Analysis:** Classifies successful requests, redirects, client errors, and server errors.
- **IP Traffic Analysis:** Identifies IP addresses generating unusually high request volumes.
- **Failed Login Detection:** Tracks repeated failed login attempts.
- **Brute Force Detection:** Identifies repeated failed login attempts within a 60-second window.
- **Security Classification:** Categorizes IP activity by severity.
- **Invalid Log Detection:** Identifies malformed log entries and invalid timestamps.
- **CSV Reports:** Automatically exports analysis results into CSV files.

## 🛠️ Technologies Used

- Python
- Regular Expressions
- CSV Module
- Collections
- DateTime
- pathlib
- unittest

## 📁 Project Structure

```text
LogLens/
│
├── data/
│   └── sample.log
│
├── reports/
│   ├── log_report.csv
│   ├── suspicious_ips.csv
│   ├── failed_login_report.csv
│   ├── brute_force_report.csv
│   └── security_classification.csv
│
├── src/
│   └── analyzer.py
│
├── tests/
│   └── test_analyzer.py
│
└── README.md
```

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/shriii310/my-first-project.git
```

### 2. Navigate to the LogLens directory

```bash
cd my-first-project/LogLens
```

### 3. Run the analyzer

```bash
python src/analyzer.py
```

The program reads the sample log file and generates CSV reports inside the `reports/` directory.

## 🧪 Run Automated Tests

LogLens uses Python's built-in unittest framework.

Run:

```bash
python -m unittest discover -s tests -v
```

### Test Results

The following five automated tests have been successfully executed:

| Test | Status |
|---|---|
| HTTP Status Classification | PASS |
| Suspicious IP Detection | PASS |
| Failed Login Detection | PASS |
| Brute Force Detection | PASS |
| Invalid Log Detection | PASS |

**Result: 5/5 tests passed.**

## 📊 Generated Reports

| Report | Description |
|---|---|
| `log_report.csv` | Overall log analysis statistics |
| `suspicious_ips.csv` | IP addresses with high request volumes |
| `failed_login_report.csv` | IP addresses with repeated failed logins |
| `brute_force_report.csv` | Possible brute-force activity |
| `security_classification.csv` | Security severity classification |

## 🔐 Security Detection Logic

LogLens currently uses configurable thresholds to identify suspicious activity.

- High request volume: More than 5 requests from an IP.
- Repeated failed logins: More than 3 failed login attempts.
- Brute-force detection: More than 3 failed login attempts within 60 seconds.

These are basic detection rules for learning and demonstration purposes, not a replacement for a production security monitoring system.

## 🎯 Project Objective

The objective of LogLens is to develop practical experience in Python automation, server log analysis, security event detection, and report generation.

This project is part of my journey toward developing practical skills in Python, networking, cybersecurity, and DevOps.

## 👨‍💻 Author

**Shrived Shivarkar**

GitHub: [@shriii310](https://github.com/shriii310)

---

⭐ If you find this project interesting, feel free to explore the repository!