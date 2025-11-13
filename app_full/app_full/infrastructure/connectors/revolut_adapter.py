import httpx

from app_full.domain.bank_connector.adapter import BankConnectorAdapter, PaymentResult
from app_full.domain.payment.models import Payment
from app_full.infrastructure.connectors.base import SimplePaymentResult


class RevolutConnectorAdapter(BankConnectorAdapter):
    async def send_payment(self, payment: Payment) -> PaymentResult:
        # Example only: we don't actually call an external API here.
        async with httpx.AsyncClient(timeout=5) as client:
            # In a real implementation you'd POST to an external endpoint.
            # await client.post("https://api.example.com/payments", json={...})
            pass
        return SimplePaymentResult(success=True)
