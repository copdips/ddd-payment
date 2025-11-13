from app_full.domain.bank_connector.factory import ConnectorFactory
from app_full.domain.bank_connector.models import BankAccount
from app_full.domain.payment.models import Payment
from app_full.domain.payment.repository import PaymentRepository


class PaymentDomainService:
    """Business rules: how to execute a payment"""

    def __init__(self, repo: PaymentRepository, connector_factory: ConnectorFactory):
        self._repo = repo
        self._factory = connector_factory

    async def execute_payment(self, payment_id: str, account: BankAccount) -> Payment:
        payment = await self._repo.get(payment_id)
        if not payment:
            raise ValueError("Payment not found")

        payment.validate()

        connector = await self._factory.get_for_account(account)
        result = await connector.send_payment(payment)

        if result.success:
            payment.mark_executed()
        else:
            payment.mark_failed()

        await self._repo.save(payment)
        return payment
