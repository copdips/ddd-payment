from decimal import Decimal

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app_full.domain.bank_connector.factory import ConnectorFactory
from app_full.domain.bank_connector.models import BankAccount
from app_full.infrastructure.connectors.base import MockConnector
from app_full.infrastructure.connectors.bnp_adapter import BNPConnectorAdapter
from app_full.infrastructure.connectors.revolut_adapter import RevolutConnectorAdapter
from app_full.infrastructure.persistence.database import async_session_factory
from app_full.infrastructure.persistence.payment_repo_sql import SQLPaymentRepository
from app_full.use_cases.execute_payment import ExecutePaymentUseCase

router = APIRouter(prefix="/payments", tags=["payments"])


class PaymentCreateRequest(BaseModel):
    payment_id: str = Field(..., description="Client-side generated ID or ULID")
    source_account_id: str
    source_bank_code: str
    destination_iban: str
    amount: Decimal
    currency: str = "EUR"


class PaymentResponse(BaseModel):
    id: str
    status: str


@router.post("/execute", response_model=PaymentResponse)
async def create_and_execute_payment(body: PaymentCreateRequest):
    account = BankAccount(
        id=body.source_account_id,
        bank_code=body.source_bank_code,
        iban="IBAN_NOT_USED_HERE",
    )

    async with async_session_factory() as session:
        repo = SQLPaymentRepository(session)
        factory = ConnectorFactory(
            {
                "REVOLUT": RevolutConnectorAdapter(),
                "BNP": BNPConnectorAdapter(),
                "MOCK": MockConnector(),
            }
        )
        use_case = ExecutePaymentUseCase(repo, factory)

        try:
            payment = await use_case.create_and_execute(
                payment_id=body.payment_id,
                source_account=account,
                destination_iban=body.destination_iban,
                amount=body.amount,
                currency=body.currency,
            )
        except ValueError as e:
            raise HTTPException(status_code=400, detail=str(e))

    return PaymentResponse(id=payment.id, status=payment.status.value)
