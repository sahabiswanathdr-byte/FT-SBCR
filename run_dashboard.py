"""Start the FT-SBCR dashboard:  python run_dashboard.py  [--port 8050] [--no-browser]"""
import argparse
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from webapp.app import run  # noqa: E402

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", type=int, default=8050)
    ap.add_argument("--no-browser", action="store_true")
    a = ap.parse_args()
    run(port=a.port, open_browser=not a.no_browser)
