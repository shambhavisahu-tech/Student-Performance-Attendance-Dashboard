"""Verify the Streamlit dashboard renders and its attendance filter works."""

import unittest
from pathlib import Path

from streamlit.testing.v1 import AppTest


ROOT = Path(__file__).resolve().parents[1]
APP_FILE = ROOT / "app" / "streamlit_app.py"


class DashboardTests(unittest.TestCase):
    def test_dashboard_and_attendance_filter(self):
        app = AppTest.from_file(str(APP_FILE)).run(timeout=30)
        self.assertFalse(app.exception)
        self.assertEqual(len(app.metric), 4)
        self.assertEqual(len(app.get("vega_lite_chart")), 3)

        app.selectbox[0].select("Below 75%").run(timeout=30)
        self.assertFalse(app.exception)
        self.assertEqual(str(app.metric[0].value), "8")
        self.assertEqual(str(app.metric[3].value), "8")


if __name__ == "__main__":
    unittest.main(verbosity=2)
