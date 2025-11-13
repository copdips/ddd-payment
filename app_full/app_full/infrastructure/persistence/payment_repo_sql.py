from decimal import Decimal
from typing import Optional

from sqlalchemy import select

from app_full.domain.payment.models import Payment
from app_full.domain.payment.repository import PaymentRepository
from app_full.infrastructure.persistence.database import AsyncSession
from app_full.infrastructure.persistence.tables import PaymentTable


class SQLPaymentRepository(PaymentRepository):
    def __init__(self, session: AsyncSession):
        self._session = session

    async def get(self, payment_id: str) -> Optional[Payment]:
        stmt = select(PaymentTable).where(PaymentTable.id == payment_id)
        result = await self._session.execute(stmt)
        row: PaymentTable | None = result.scalar_one_or_none()
        if row is None:
            return None

        return Payment(
            id=row.id,
            source_account_id=row.source_account_id,
            destination_iban=row.destination_iban,
            amount=Decimal(row.amount),
            currency=row.currency,
            status=row.status,
            created_at=row.created_at,
        )

    async def save(self, payment: Payment) -> None:
        existing = await self._session.get(PaymentTable, payment.id)
        if existing is None:
            existing = PaymentTable(
                id=payment.id,
                source_account_id=payment.source_account_id,
                destination_iban=payment.destination_iban,
                amount=payment.amount,
                currency=payment.currency,
                status=payment.status,
                created_at=payment.created_at,
            )
            self._session.add(existing)
        else:
            existing.status = payment.status
        await self._session.commit()
