import logging
import sys
from pathlib import Path

if getattr(sys, "frozen", False):
    BASE_DIR = Path(sys.executable).resolve().parent
else:
    BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_DIR = BASE_DIR / "data" / "input"
OUTPUT_DIR = BASE_DIR / "data" / "output"
LOGS_DIR = BASE_DIR / "logs"

TRANSACTIONS_RAW_FILE = INPUT_DIR / "transactions_raw.csv"
TRANSACTIONS_CLEAN_FILE = OUTPUT_DIR / "clean_transactions.csv"
TRANSACTIONS_REJECTED_FILE = OUTPUT_DIR / "rejected_transactions.csv"
SUMMARY_REPORT_FILE = OUTPUT_DIR / "summary_report.json"
LOG_FILE = LOGS_DIR / "app.log"


def create_directories() -> None:
    INPUT_DIR.mkdir(parents=True, exist_ok=True)
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    LOGS_DIR.mkdir(parents=True, exist_ok=True)


def setup_logging() -> None:
    create_directories()
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
        handlers=[
            logging.FileHandler(LOG_FILE, encoding="utf-8"),
            logging.StreamHandler(),
        ],
    )