import unittest
from unittest.mock import patch
from src.monitor import check_alerts, get_system_metrics


class TestLinuxServerMonitor(unittest.TestCase):

    def test_normal_usage_generates_no_alerts(self):

        metrics = {
            "cpu": 30,
            "ram": 40,
            "disk": 50
        }

        alerts = check_alerts(metrics)

        self.assertEqual(alerts, [])

    def test_high_cpu_generates_alert(self):

        metrics = {
            "cpu": 90,
            "ram": 40,
            "disk": 50
        }

        alerts = check_alerts(metrics)

        self.assertIn("HIGH CPU USAGE", alerts)

    def test_high_ram_generates_alert(self):

        metrics = {
            "cpu": 30,
            "ram": 95,
            "disk": 50
        }

        alerts = check_alerts(metrics)

        self.assertIn("HIGH RAM USAGE", alerts)

    def test_high_disk_generates_alert(self):

        metrics = {
            "cpu": 30,
            "ram": 40,
            "disk": 95
        }

        alerts = check_alerts(metrics)

        self.assertIn("HIGH DISK USAGE", alerts)

    def test_multiple_alerts(self):

        metrics = {
            "cpu": 95,
            "ram": 95,
            "disk": 95
        }

        alerts = check_alerts(metrics)

        self.assertEqual(len(alerts), 3)


if __name__ == "__main__":
    unittest.main()