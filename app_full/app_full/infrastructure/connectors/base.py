from dataclasses import dataclass

from app_full.domain.bank_connector.adapter import BankConnectorAdapter, PaymentResult
from app_full.domain.payment.models import Payment


@dataclass
class SimplePaymentResult:
    success: bool
    error_message: str | None = None


class MockConnector(BankConnectorAdapter):
    """For local development: always succeed."""

    async def send_payment(self, payment: Payment) -> PaymentResult:
        return SimplePaymentResult(success=True)
