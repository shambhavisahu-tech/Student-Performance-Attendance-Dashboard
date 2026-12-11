"""Run generation, cleaning, analysis, and tests in project order."""

import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = [
    ROOT / "src" / "generate_data.py",
    ROOT / "src" / "clean_data.py",
    ROOT / "src" / "analyze.py",
    ROOT / "src" / "run_sqlite_queries.py",
    ROOT / "tests" / "test_pipeline.py",
    ROOT / "tests" / "test_dashboard.py",
]


def main():
    for script in SCRIPTS:
        subprocess.run([sys.executable, str(script)], cwd=ROOT, check=True)


if __name__ == "__main__":
    main()
