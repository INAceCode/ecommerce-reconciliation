# E-Commerce Transaction Reconciliation Engine

Modular Python ETL pipeline designed to validate, clean, and reconcile raw e-commerce payment gateway exports (`CSV`), separating valid transactions from corrupted records and generating an automated executive summary (`JSON`).

## Features
- **Strict Validation Rules:** Filters empty or duplicate `transaction_id`, non-numeric or `<= 0` amounts, malformed emails, and unsupported statuses (`COMPLETED`, `PENDING`, `REFUNDED`).
- **Defensive I/O:** Validates required CSV headers before processing and handles OS-level file errors safely.
- **Audit Logging:** Dual output logging (console + `logs/app.log`) with zero `print()` statements.
- **Automated Reporting:** Outputs `clean_transactions.csv`, `rejected_transactions.csv` (with exact rejection reasons), and `summary_report.json`.

## Project Structure
```text
ecommerce_reconciliation/
├── data/
│   ├── input/          # Raw CSV files
│   └── output/         # Generated clean/rejected CSVs and JSON report
├── logs/               # Execution logs (app.log)
├── src/
│   ├── config.py       # Pathlib routing & logging setup
│   ├── models.py       # Transaction dataclass
│   ├── validator.py    # Business validation rules
│   └── storage.py      # CSV/JSON I/O layer
└── main.py             # Pipeline orchestrator