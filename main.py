import logging
from datetime import datetime

from src.config import (
    SUMMARY_REPORT_FILE,
    TRANSACTIONS_CLEAN_FILE,
    TRANSACTIONS_RAW_FILE,
    TRANSACTIONS_REJECTED_FILE,
    setup_logging,
)
from src.models import Transaction
from src.storage import StorageManager
from src.validator import TransactionValidator

logger = logging.getLogger(__name__)


def run_pipeline() -> None:
    setup_logging()
    logger.info("Iniciando proceso de reconciliación...")

    storage = StorageManager()
    validator = TransactionValidator()

    raw_rows = storage.read_raw_transactions(TRANSACTIONS_RAW_FILE)

    clean_rows: list[dict] = []
    rejected_rows: list[dict] = []
    total_approved_amount: float = 0.0
    rejection_reasons_count: dict[str, int] = {}

    for row in raw_rows:
        try:
            amount = float((row.get("amount") or "").strip())
        except (ValueError, TypeError):
            reason = "Invalid amount format"
            rejected_row = row.copy()
            rejected_row["rejection_reason"] = reason
            rejected_rows.append(rejected_row)
            rejection_reasons_count[reason] = rejection_reasons_count.get(reason, 0) + 1
            continue

        transaction = Transaction(
            transaction_id=(row.get("transaction_id") or "").strip(),
            amount=amount,
            email=(row.get("email") or "").strip(),
            status=(row.get("status") or "").strip(),
            raw_data=row,
        )
        is_valid, reason = validator.validate(transaction)

        if is_valid:
            clean_rows.append(row)
            total_approved_amount += transaction.amount
        else:
            rejected_row = row.copy()
            rejected_row["rejection_reason"] = reason
            rejected_rows.append(rejected_row)
            rejection_reasons_count[reason] = rejection_reasons_count.get(reason, 0) + 1

    summary_report = {
        "generated_at": datetime.now().isoformat(),
        "total_transactions": len(raw_rows),
        "total_approved_transactions": len(clean_rows),
        "total_rejected_transactions": len(rejected_rows),
        "total_approved_amount": round(total_approved_amount, 2),
        "rejection_reasons": rejection_reasons_count,
    }

    storage.save_clean_transactions(TRANSACTIONS_CLEAN_FILE, clean_rows)
    storage.save_rejected_transactions(TRANSACTIONS_REJECTED_FILE, rejected_rows)
    storage.save_summary_report(SUMMARY_REPORT_FILE, summary_report)

    logger.info("Proceso finalizado con éxito.")


if __name__ == "__main__":
    try:
        run_pipeline()
    except Exception as e:
        logger.critical("Fallo crítico durante la ejecución del pipeline: %s", e)