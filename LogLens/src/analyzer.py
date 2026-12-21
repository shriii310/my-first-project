import re
import csv
from pathlib import Path
from collections import Counter, defaultdict
from datetime import datetime


# ==========================================
# PROJECT CONFIGURATION
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent

LOG_FILE = BASE_DIR / "data" / "sample.log"
REPORT_DIR = BASE_DIR / "reports"

SUSPICIOUS_THRESHOLD = 5
FAILED_LOGIN_THRESHOLD = 3
BRUTE_FORCE_THRESHOLD = 3
TIME_WINDOW_SECONDS = 60

LOG_PATTERN = re.compile(
    r'(\d+\.\d+\.\d+\.\d+).*?\[([^\]]+)\]\s+"(.*?)"\s+(\d{3})$'
)

TIMESTAMP_FORMAT = "%d/%b/%Y:%H:%M:%S %z"


# ==========================================
# MAIN LOG ANALYZER
# ==========================================

def analyze_logs():

    status_codes = Counter()
    ip_addresses = Counter()
    failed_login_attempts = Counter()
    login_timestamps = defaultdict(list)

    total_requests = 0

    invalid_lines = 0
    invalid_timestamps = 0
    invalid_line_numbers = []

    # Check whether log file exists

    if not LOG_FILE.is_file():
        print("\nERROR: Log file not found!")
        print(f"Expected location: {LOG_FILE}")
        print("Please check your data folder.")
        return

    # ======================================
    # READ AND PARSE LOG FILE
    # ======================================

    print("\nReading log file...")

    with open(LOG_FILE, "r", encoding="utf-8", errors="replace") as file:

        for line_number, line in enumerate(file, start=1):

            line = line.strip()

            if not line:
                continue

            match = LOG_PATTERN.search(line)

            # Invalid log entry detection

            if not match:
                invalid_lines += 1
                invalid_line_numbers.append(line_number)
                continue

            ip, timestamp, request, status = match.groups()

            total_requests += 1

            ip_addresses[ip] += 1
            status_codes[status] += 1

            # Track failed login attempts

            if status == "401" and "/login" in request:

                failed_login_attempts[ip] += 1

                try:

                    log_time = datetime.strptime(
                        timestamp,
                        TIMESTAMP_FORMAT
                    )

                    login_timestamps[ip].append(log_time)

                except ValueError:

                    invalid_timestamps += 1

    # ======================================
    # HTTP STATUS CLASSIFICATION
    # ======================================

    successful_requests = sum(
        count for status, count in status_codes.items()
        if 200 <= int(status) < 300
    )

    redirect_requests = sum(
        count for status, count in status_codes.items()
        if 300 <= int(status) < 400
    )

    client_errors = sum(
        count for status, count in status_codes.items()
        if 400 <= int(status) < 500
    )

    server_errors = sum(
        count for status, count in status_codes.items()
        if 500 <= int(status) < 600
    )

    failed_requests = client_errors + server_errors

    error_percentage = (
        (failed_requests / total_requests) * 100
        if total_requests > 0 else 0
    )

    # ======================================
    # SUSPICIOUS IP DETECTION
    # ======================================

    suspicious_ips = {

        ip: count
        for ip, count in ip_addresses.items()
        if count > SUSPICIOUS_THRESHOLD

    }

    # ======================================
    # FAILED LOGIN DETECTION
    # ======================================

    suspicious_login_ips = {

        ip: count
        for ip, count in failed_login_attempts.items()
        if count > FAILED_LOGIN_THRESHOLD

    }

    # ======================================
    # TIME-BASED BRUTE FORCE DETECTION
    # ======================================

    brute_force_ips = {}

    for ip, timestamps in login_timestamps.items():

        timestamps.sort()

        left = 0
        max_attempts = 0

        for right in range(len(timestamps)):

            while (
                timestamps[right] - timestamps[left]
            ).total_seconds() > TIME_WINDOW_SECONDS:

                left += 1

            attempts = right - left + 1

            max_attempts = max(max_attempts, attempts)

        if max_attempts > BRUTE_FORCE_THRESHOLD:

            brute_force_ips[ip] = {
                "attempts": max_attempts
            }

    # ======================================
    # SECURITY SEVERITY CLASSIFICATION
    # ======================================

    security_classification = {}

    for ip in ip_addresses:

        severity = "INFO"
        reason = "Normal activity"

        if ip in suspicious_ips:

            severity = "WARNING"
            reason = "High request volume"

        if ip in suspicious_login_ips:

            severity = "MEDIUM"
            reason = "Repeated failed login attempts"

        if ip in brute_force_ips:

            attempts = brute_force_ips[ip]["attempts"]

            if attempts >= 10:

                severity = "CRITICAL"
                reason = "High-volume possible brute-force activity"

            elif attempts >= 6:

                severity = "HIGH"
                reason = "Possible brute-force activity"

            else:

                severity = "MEDIUM"
                reason = "Possible brute-force activity"

        security_classification[ip] = {

            "severity": severity,
            "reason": reason

        }

    # ======================================
    # MAIN REPORT
    # ======================================

    report_data = {

        "Total Requests": total_requests,
        "Successful Requests": successful_requests,
        "Redirect Requests": redirect_requests,
        "Client Errors": client_errors,
        "Server Errors": server_errors,
        "Total Failed Requests": failed_requests,
        "Error Percentage": f"{error_percentage:.2f}%",

        "Invalid Log Entries": invalid_lines,
        "Invalid Timestamps": invalid_timestamps,

        "Total Suspicious IPs": len(suspicious_ips),
        "Total Failed Login IPs": len(suspicious_login_ips),
        "Total Possible Brute Force IPs": len(brute_force_ips)

    }

    # ======================================
    # EXPORT ALL CSV REPORTS
    # ======================================

    export_report(report_data)

    export_suspicious_report(suspicious_ips)

    export_failed_login_report(suspicious_login_ips)

    export_brute_force_report(brute_force_ips)

    export_security_classification(security_classification)

    # ======================================
    # DISPLAY MAIN REPORT
    # ======================================

    print("\n========== LOGLENS REPORT ==========")

    for metric, value in report_data.items():

        print(f"{metric}: {value}")

    print("\nStatus Code Summary:")

    for status, count in sorted(status_codes.items()):

        print(f"HTTP {status}: {count}")

    print("\nTop IP Addresses:")

    for ip, count in ip_addresses.most_common(5):

        print(f"{ip}: {count} requests")

    # ======================================
    # INVALID LOG REPORT
    # ======================================

    print("\n========== INVALID LOG DETECTION ==========")

    print(f"Invalid Log Entries: {invalid_lines}")
    print(f"Invalid Timestamps: {invalid_timestamps}")

    if invalid_line_numbers:

        print("\nInvalid log line numbers:")

        for number in invalid_line_numbers[:10]:

            print(f"Line {number}")

        if len(invalid_line_numbers) > 10:

            print(
                f"...and {len(invalid_line_numbers) - 10} more"
            )

    else:

        print("All log entries passed format validation.")

    # ======================================
    # SUSPICIOUS IP REPORT
    # ======================================

    print("\n========== SUSPICIOUS IP DETECTION ==========")

    print(
        f"Detection Threshold: More than "
        f"{SUSPICIOUS_THRESHOLD} requests"
    )

    if suspicious_ips:

        for ip, count in suspicious_ips.items():

            print(f"\nWARNING: Suspicious IP detected: {ip}")
            print(f"Total Requests: {count}")

    else:

        print("No suspicious IP addresses detected.")

    print(f"\nTotal Suspicious IPs: {len(suspicious_ips)}")

    # ======================================
    # FAILED LOGIN REPORT
    # ======================================

    print("\n========== FAILED LOGIN DETECTION ==========")

    print(
        f"Detection Threshold: More than "
        f"{FAILED_LOGIN_THRESHOLD} failed login attempts"
    )

    if suspicious_login_ips:

        for ip, count in suspicious_login_ips.items():

            print(f"\nWARNING: Multiple failed login attempts: {ip}")
            print(f"Failed Login Attempts: {count}")

    else:

        print("No suspicious login activity detected.")

    print(
        f"\nTotal Suspicious Login IPs: "
        f"{len(suspicious_login_ips)}"
    )

    # ======================================
    # BRUTE FORCE REPORT
    # ======================================

    print("\n========== BRUTE FORCE DETECTION ==========")

    print(f"Time Window: {TIME_WINDOW_SECONDS} seconds")

    print(
        f"Detection Threshold: More than "
        f"{BRUTE_FORCE_THRESHOLD} attempts"
    )

    if brute_force_ips:

        for ip, details in brute_force_ips.items():

            print(f"\nWARNING: Possible brute-force activity: {ip}")

            print(f"Failed Attempts: {details['attempts']}")

    else:

        print("No possible brute-force activity detected.")

    print(
        f"\nTotal Possible Brute Force IPs: "
        f"{len(brute_force_ips)}"
    )

    # ======================================
    # SECURITY CLASSIFICATION REPORT
    # ======================================

    print("\n========== SECURITY CLASSIFICATION ==========")

    for ip, details in security_classification.items():

        print(f"\nIP Address: {ip}")

        print(f"Severity: {details['severity']}")

        print(f"Reason: {details['reason']}")

    print("\n============================================")


# ==========================================
# CSV EXPORT HELPER
# ==========================================

def save_csv(filename, headers, rows):

    REPORT_DIR.mkdir(parents=True, exist_ok=True)

    report_file = REPORT_DIR / filename

    with open(
        report_file,
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.writer(file)

        writer.writerow(headers)

        writer.writerows(rows)

    print(f"CSV report saved successfully: {report_file}")


# ==========================================
# EXPORT MAIN REPORT
# ==========================================

def export_report(report_data):

    rows = [

        [metric, value]
        for metric, value in report_data.items()

    ]

    save_csv(
        "log_report.csv",
        ["Metric", "Value"],
        rows
    )


# ==========================================
# EXPORT SUSPICIOUS IP REPORT
# ==========================================

def export_suspicious_report(suspicious_ips):

    rows = [

        [ip, count, "Suspicious"]
        for ip, count in suspicious_ips.items()

    ]

    save_csv(
        "suspicious_ips.csv",
        ["IP Address", "Total Requests", "Alert"],
        rows
    )


# ==========================================
# EXPORT FAILED LOGIN REPORT
# ==========================================

def export_failed_login_report(suspicious_login_ips):

    rows = [

        [ip, count, "Suspicious"]
        for ip, count in suspicious_login_ips.items()

    ]

    save_csv(
        "failed_login_report.csv",
        ["IP Address", "Failed Login Attempts", "Alert"],
        rows
    )


# ==========================================
# EXPORT BRUTE FORCE REPORT
# ==========================================

def export_brute_force_report(brute_force_ips):

    rows = []

    for ip, details in brute_force_ips.items():

        attempts = details["attempts"]

        severity = (

            "CRITICAL" if attempts >= 10

            else "HIGH" if attempts >= 6

            else "MEDIUM"

        )

        rows.append([

            ip,
            attempts,
            TIME_WINDOW_SECONDS,
            severity,
            "Possible Brute Force"

        ])

    save_csv(
        "brute_force_report.csv",
        [
            "IP Address",
            "Failed Attempts",
            "Time Window (Seconds)",
            "Severity",
            "Alert"
        ],
        rows
    )


# ==========================================
# EXPORT SECURITY CLASSIFICATION
# ==========================================

def export_security_classification(security_classification):

    rows = []

    for ip, details in security_classification.items():

        rows.append([

            ip,
            details["severity"],
            details["reason"]

        ])

    save_csv(
        "security_classification.csv",
        ["IP Address", "Severity", "Reason"],
        rows
    )


# ==========================================
# PROGRAM ENTRY POINT
# ==========================================

if __name__ == "__main__":

    analyze_logs()
