from abc import ABC, abstractmethod
from typing import Optional

from app_full.domain.payment.models import Payment


class PaymentRepository(ABC):
    @abstractmethod
    async def get(self, payment_id: str) -> Optional[Payment]:
        raise NotImplementedError

    @abstractmethod
    async def save(self, payment: Payment) -> None:
        raise NotImplementedError
