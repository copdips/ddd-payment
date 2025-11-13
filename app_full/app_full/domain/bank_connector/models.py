from dataclasses import dataclass


@dataclass
class BankAccount:
    id: str
    bank_code: str      # e.g. "BNP", "REVOLUT", "MOCK"
    iban: str
