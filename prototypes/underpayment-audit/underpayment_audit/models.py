"""Core data types. Money is always Decimal, never float."""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date
from decimal import Decimal, ROUND_HALF_UP
from typing import Optional

CENT = Decimal("0.01")


def money(value) -> Decimal:
    """Parse a money-ish value ("$1,234.50", "12", Decimal) into a 2-dp Decimal."""
    if value is None:
        return Decimal("0.00")
    if isinstance(value, Decimal):
        return value.quantize(CENT, rounding=ROUND_HALF_UP)
    text = str(value).strip().replace("$", "").replace(",", "")
    if text == "":
        return Decimal("0.00")
    return Decimal(text).quantize(CENT, rounding=ROUND_HALF_UP)


def normalize_payer(name: str) -> str:
    """Case/space-insensitive payer key so 'ACME Health Plan ' matches 'Acme Health Plan'."""
    return " ".join((name or "").upper().split())


@dataclass
class Adjustment:
    """One CAS adjustment: group (CO/PR/OA/PI/CR), CARC reason code, amount."""
    group: str
    reason: str
    amount: Decimal

    @property
    def code(self) -> str:
        return f"{self.group}-{self.reason}"


@dataclass
class PaymentLine:
    """One paid (or denied) service line from a remittance."""
    claim_id: str
    payer: str
    cpt_code: str
    paid: Decimal
    billed: Decimal = Decimal("0.00")
    units: Decimal = Decimal("1")
    modifier: str = ""
    service_date: Optional[date] = None
    allowed: Optional[Decimal] = None          # AMT*B6 / allowed column, if reported
    patient_responsibility: Decimal = Decimal("0.00")
    adjustments: list[Adjustment] = field(default_factory=list)
    line_id: str = ""

    @property
    def effective_allowed(self) -> Decimal:
        """Payer-recognised allowed amount.

        Prefer the explicitly reported allowed amount; otherwise reconstruct it as
        paid + patient responsibility (deductible + coinsurance + copay).
        """
        if self.allowed is not None:
            return self.allowed
        return money(self.paid + self.patient_responsibility)

    @property
    def adjustment_codes(self) -> str:
        return " ".join(a.code for a in self.adjustments)
