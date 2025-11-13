from decimal import Decimal

from app_full.domain.bank_connector.factory import ConnectorFactory
from app_full.domain.bank_connector.models import BankAccount
from app_full.domain.payment.models import Payment
from app_full.domain.payment.repository import PaymentRepository
from app_full.domain.payment.services import PaymentDomainService


class ExecutePaymentUseCase:
    """Application service: define the workflow for executing a payment."""

    def __init__(
        self,
        payment_repo: PaymentRepository,
        connector_factory: ConnectorFactory,
    ):
        self._payment_repo = payment_repo
        self._connector_factory = connector_factory

    async def create_and_execute(
        self,
        payment_id: str,
        source_account: BankAccount,
        destination_iban: str,
        amount: Decimal,
        currency: str,
    ) -> Payment:
        # create + execute for demo purposes
        payment = Payment(
            id=payment_id,
            source_account_id=source_account.id,
            destination_iban=destination_iban,
            amount=amount,
            currency=currency,
        )
        payment.validate()
        await self._payment_repo.save(payment)

        domain_service = PaymentDomainService(self._payment_repo, self._connector_factory)
        return await domain_service.execute_payment(payment_id, source_account)
