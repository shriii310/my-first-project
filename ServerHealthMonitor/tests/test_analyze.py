import unittest
import tempfile
import csv
from pathlib import Path
from io import StringIO
from contextlib import redirect_stdout

import analyze


class TestHealthAnalyzer(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()

        self.original_csv = analyze.CSV_FILE
        self.original_summary = analyze.SUMMARY_FILE

        self.csv_file = Path(self.temp_dir.name) / "health_log.csv"
        self.summary_file = Path(self.temp_dir.name) / "health_summary.txt"

        analyze.CSV_FILE = self.csv_file
        analyze.SUMMARY_FILE = self.summary_file

    def tearDown(self):
        analyze.CSV_FILE = self.original_csv
        analyze.SUMMARY_FILE = self.original_summary

        self.temp_dir.cleanup()

    def create_sample_csv(self):
        headers = [
            "Timestamp",
            "CPU Usage (%)",
            "RAM Usage (%)",
            "Disk Usage (%)",
            "Network Sent (MB)",
            "Network Received (MB)",
            "Health Status",
            "Alerts"
        ]

        records = [
            ["2026-12-22 10:00:00", "20", "60", "50",
             "10", "20", "HEALTHY", "None"],

            ["2026-12-22 10:05:00", "80", "90", "95",
             "15", "25", "WARNING", "High RAM usage; Low disk space"]
        ]

        with open(self.csv_file, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(headers)
            writer.writerows(records)

    def test_summary_report_generation(self):
        self.create_sample_csv()

        analyze.analyze_health()

        self.assertTrue(self.summary_file.exists())

        report = self.summary_file.read_text(encoding="utf-8")

        self.assertIn("Total Monitoring Records: 2", report)
        self.assertIn("Average CPU Usage: 50.00%", report)
        self.assertIn("WARNING: 1", report)
        self.assertIn("Low disk space: 1 occurrences", report)

    def test_missing_csv_file(self):
        output = StringIO()

        with redirect_stdout(output):
            analyze.analyze_health()

        self.assertIn(
            "ERROR: Health log not found",
            output.getvalue()
        )


if __name__ == "__main__":
    unittest.main()