from dataclasses import dataclass
from datetime import datetime, timezone
from decimal import Decimal
from enum import Enum


class PaymentStatus(str, Enum):
    PENDING = "pending"
    EXECUTED = "executed"
    FAILED = "failed"


@dataclass
class Payment:
    id: str
    source_account_id: str
    destination_iban: str
    amount: Decimal
    currency: str
    status: PaymentStatus = PaymentStatus.PENDING
    created_at: datetime = datetime.now(timezone.utc)

    def validate(self) -> None:
        if self.amount <= 0:
            raise ValueError("Amount must be greater than zero")
        if len(self.destination_iban) < 10:
            raise ValueError("Invalid IBAN")

    def mark_executed(self) -> None:
        if self.status is not PaymentStatus.PENDING:
            raise ValueError("Cannot execute from non-pending state")
        self.status = PaymentStatus.EXECUTED

    def mark_failed(self) -> None:
        if self.status is not PaymentStatus.PENDING:
            raise ValueError("Cannot fail from non-pending state")
        self.status = PaymentStatus.FAILED
