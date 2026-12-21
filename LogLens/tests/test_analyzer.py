import sys
import csv
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from contextlib import redirect_stdout
from io import StringIO

# Allow Python to find analyzer.py inside src
PROJECT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_DIR / "src"))

import analyzer


class TestLogLens(unittest.TestCase):

    def run_analyzer(self, log_lines):

        self.temp_dir = tempfile.TemporaryDirectory()
        temp_path = Path(self.temp_dir.name)

        log_file = temp_path / "sample.log"
        report_dir = temp_path / "reports"

        log_file.write_text(
            "\n".join(log_lines),
            encoding="utf-8"
        )

        with patch.object(analyzer, "LOG_FILE", log_file), \
             patch.object(analyzer, "REPORT_DIR", report_dir), \
             redirect_stdout(StringIO()):

            analyzer.analyze_logs()

        self.report_dir = report_dir

    def read_report(self, filename):

        report_path = self.report_dir / filename

        with open(report_path, "r", encoding="utf-8") as file:
            return list(csv.DictReader(file))

    def test_http_status_classification(self):

        logs = [
            '192.168.1.1 - - [21/Dec/2026:10:00:00 +0000] "GET / HTTP/1.1" 200',
            '192.168.1.2 - - [21/Dec/2026:10:00:01 +0000] "GET /home HTTP/1.1" 302',
            '192.168.1.3 - - [21/Dec/2026:10:00:02 +0000] "GET /missing HTTP/1.1" 404',
            '192.168.1.4 - - [21/Dec/2026:10:00:03 +0000] "GET /error HTTP/1.1" 500'
        ]

        self.run_analyzer(logs)

        report = self.read_report("log_report.csv")
        metrics = {row["Metric"]: row["Value"] for row in report}

        self.assertEqual(metrics["Total Requests"], "4")
        self.assertEqual(metrics["Successful Requests"], "1")
        self.assertEqual(metrics["Redirect Requests"], "1")
        self.assertEqual(metrics["Client Errors"], "1")
        self.assertEqual(metrics["Server Errors"], "1")

        self.temp_dir.cleanup()

    def test_suspicious_ip_detection(self):

        logs = [
            f'192.168.1.99 - - [21/Dec/2026:10:00:{i:02d} +0000] "GET / HTTP/1.1" 200'
            for i in range(6)
        ]

        self.run_analyzer(logs)

        report = self.read_report("suspicious_ips.csv")

        self.assertEqual(len(report), 1)
        self.assertEqual(report[0]["IP Address"], "192.168.1.99")
        self.assertEqual(report[0]["Total Requests"], "6")

        self.temp_dir.cleanup()

    def test_failed_login_detection(self):

        logs = [
            f'192.168.1.88 - - [21/Dec/2026:10:00:{i:02d} +0000] "POST /login HTTP/1.1" 401'
            for i in range(4)
        ]

        self.run_analyzer(logs)

        report = self.read_report("failed_login_report.csv")

        self.assertEqual(len(report), 1)
        self.assertEqual(report[0]["IP Address"], "192.168.1.88")
        self.assertEqual(report[0]["Failed Login Attempts"], "4")

        self.temp_dir.cleanup()

    def test_brute_force_detection(self):

        logs = [
            f'192.168.1.77 - - [21/Dec/2026:10:00:{i:02d} +0000] "POST /login HTTP/1.1" 401'
            for i in range(4)
        ]

        self.run_analyzer(logs)

        report = self.read_report("brute_force_report.csv")

        self.assertEqual(len(report), 1)
        self.assertEqual(report[0]["IP Address"], "192.168.1.77")
        self.assertEqual(report[0]["Failed Attempts"], "4")
        self.assertEqual(report[0]["Severity"], "MEDIUM")

        self.temp_dir.cleanup()

    def test_invalid_log_detection(self):

        logs = [
            "THIS IS AN INVALID LOG ENTRY",
            '192.168.1.55 - - [invalid-timestamp] "POST /login HTTP/1.1" 401'
        ]

        self.run_analyzer(logs)

        report = self.read_report("log_report.csv")
        metrics = {row["Metric"]: row["Value"] for row in report}

        self.assertEqual(metrics["Invalid Log Entries"], "1")
        self.assertEqual(metrics["Invalid Timestamps"], "1")

        self.temp_dir.cleanup()


if __name__ == "__main__":
    unittest.main(verbosity=2)