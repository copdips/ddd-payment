from abc import ABC, abstractmethod
from typing import Protocol

from app_full.domain.payment.models import Payment


class PaymentResult(Protocol):
    success: bool
    error_message: str | None


class BankConnectorAdapter(ABC):
    """Anti-corruption layer interface: hide raw bank APIs"""

    @abstractmethod
    async def send_payment(self, payment: Payment) -> PaymentResult:
        raise NotImplementedError
