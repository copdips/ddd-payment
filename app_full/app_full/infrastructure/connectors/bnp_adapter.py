from app_full.domain.bank_connector.adapter import BankConnectorAdapter, PaymentResult
from app_full.domain.payment.models import Payment
from app_full.infrastructure.connectors.base import SimplePaymentResult


class BNPConnectorAdapter(BankConnectorAdapter):
    async def send_payment(self, payment: Payment) -> PaymentResult:
        # Example only: simulate a successful payment.
        return SimplePaymentResult(success=True)
