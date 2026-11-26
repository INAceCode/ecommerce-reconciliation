from src.models import Transaction


class TransactionValidator:
    ALLOWED_STATUSES = {"COMPLETED", "PENDING", "REFUNDED"}

    def __init__(self) -> None:
        self.seen_ids: set[str] = set()

    def _is_valid_email(self, email: str) -> bool:
        email = email.strip()
        if " " in email or email.count("@") != 1:
            return False

        user, domain = email.split("@")
        if not user or not domain or "." not in domain:
            return False
        if domain.startswith(".") or domain.endswith("."):
            return False

        return True

    def validate(self, transaction: Transaction) -> tuple[bool, str | None]:
        tx_id = transaction.transaction_id.strip() if transaction.transaction_id else ""

        if not tx_id:
            return False, "Transaction ID cannot be empty"

        if tx_id in self.seen_ids:
            return False, "Duplicate transaction ID"

        if transaction.amount <= 0:
            return False, "Amount must be greater than zero"

        if not transaction.email or not self._is_valid_email(transaction.email):
            return False, "Invalid email format"

        if transaction.status not in self.ALLOWED_STATUSES:
            return False, "Invalid status"

        self.seen_ids.add(tx_id)
        return True, None
       