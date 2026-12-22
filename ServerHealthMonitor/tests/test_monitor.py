import unittest
import tempfile
import csv
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch
from io import StringIO
from contextlib import redirect_stdout

import monitor


class TestServerMonitor(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.original_csv = monitor.CSV_FILE
        monitor.CSV_FILE = Path(self.temp_dir.name) / "health_log.csv"

    def tearDown(self):
        monitor.CSV_FILE = self.original_csv
        self.temp_dir.cleanup()

    def read_csv_records(self):
        with open(monitor.CSV_FILE, newline="") as file:
            return list(csv.DictReader(file))

    @patch("monitor.psutil.net_io_counters")
    @patch("monitor.psutil.disk_usage")
    @patch("monitor.psutil.virtual_memory")
    @patch("monitor.psutil.cpu_percent")
    def test_monitor_records_system_data(
        self, mock_cpu, mock_ram, mock_disk, mock_network
    ):
        mock_cpu.return_value = 25.0
        mock_ram.return_value = SimpleNamespace(percent=60.0)
        mock_disk.return_value = SimpleNamespace(percent=50.0)
        mock_network.return_value = SimpleNamespace(
            bytes_sent=1024 * 1024,
            bytes_recv=2 * 1024 * 1024
        )

        with redirect_stdout(StringIO()):
            monitor.monitor_system()

        rows = self.read_csv_records()

        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["CPU Usage (%)"], "25.0")
        self.assertEqual(rows[0]["Health Status"], "HEALTHY")

    @patch("monitor.psutil.net_io_counters")
    @patch("monitor.psutil.disk_usage")
    @patch("monitor.psutil.virtual_memory")
    @patch("monitor.psutil.cpu_percent")
    def test_high_resource_usage_generates_alerts(
        self, mock_cpu, mock_ram, mock_disk, mock_network
    ):
        mock_cpu.return_value = 95.0
        mock_ram.return_value = SimpleNamespace(percent=90.0)
        mock_disk.return_value = SimpleNamespace(percent=95.0)
        mock_network.return_value = SimpleNamespace(
            bytes_sent=0,
            bytes_recv=0
        )

        with redirect_stdout(StringIO()):
            monitor.monitor_system()

        rows = self.read_csv_records()

        self.assertEqual(rows[0]["Health Status"], "WARNING")
        self.assertIn("High CPU usage", rows[0]["Alerts"])
        self.assertIn("High RAM usage", rows[0]["Alerts"])
        self.assertIn("Low disk space", rows[0]["Alerts"])


if __name__ == "__main__":
    unittest.main()