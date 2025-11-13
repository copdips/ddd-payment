from typing import Mapping

from app_full.domain.bank_connector.adapter import BankConnectorAdapter
from app_full.domain.bank_connector.models import BankAccount


class ConnectorFactory:
    """Decide which connector to use for a given account."""

    def __init__(self, connectors: Mapping[str, BankConnectorAdapter]):
        # keys: upper-cased bank codes
        self._connectors = {k.upper(): v for k, v in connectors.items()}

    async def get_for_account(self, account: BankAccount) -> BankConnectorAdapter:
        bank_code = account.bank_code.upper()
        try:
            return self._connectors[bank_code]
        except KeyError:
            raise ValueError(f"No connector registered for bank [{bank_code}]")
