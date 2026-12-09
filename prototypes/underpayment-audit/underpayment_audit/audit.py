"""Compare each paid line with its contracted rate and summarise the shortfall."""
from __future__ import annotations

from collections import Counter, OrderedDict
from dataclasses import dataclass, field
from decimal import Decimal
from typing import Optional

from .models import PaymentLine, money
from .parsers import RateSheet

UNDERPAID = "UNDERPAID"
OK = "OK"
OVERPAID = "OVERPAID"
DENIED = "DENIED"
NO_RATE = "NO_CONTRACT_RATE"


@dataclass
class AuditConfig:
    # Ignore variances at or below this many dollars (rounding noise).
    tolerance_abs: Decimal = Decimal("0.50")
    # ...or at or below this fraction of the expected amount (0 = off).
    tolerance_pct: Decimal = Decimal("0")
    # Most contracts pay the LESSER of billed charges or the fee schedule.
    lesser_of_billed: bool = True


@dataclass
class LineResult:
    line: PaymentLine
    status: str
    contracted_rate: Optional[Decimal] = None
    expected_allowed: Optional[Decimal] = None
    actual_allowed: Decimal = Decimal("0.00")
    shortfall: Decimal = Decimal("0.00")      # > 0 only for UNDERPAID
    variance: Decimal = Decimal("0.00")       # expected - actual (signed)


@dataclass
class PayerSummary:
    payer: str
    lines: int = 0
    lines_with_rate: int = 0
    underpaid_lines: int = 0
    denied_lines: int = 0
    no_rate_lines: int = 0
    overpaid_lines: int = 0
    claims_underpaid: int = 0
    expected_allowed: Decimal = Decimal("0.00")
    actual_allowed: Decimal = Decimal("0.00")
    total_shortfall: Decimal = Decimal("0.00")
    top_codes: list[tuple[str, Decimal]] = field(default_factory=list)

    @property
    def underpaid_rate(self) -> Decimal:
        if not self.lines_with_rate:
            return Decimal("0")
        return (Decimal(self.underpaid_lines) / self.lines_with_rate * 100).quantize(Decimal("0.1"))


@dataclass
class ClaimSummary:
    claim_id: str
    payer: str
    service_date: str
    lines: int = 0
    underpaid_lines: int = 0
    paid: Decimal = Decimal("0.00")
    expected_allowed: Decimal = Decimal("0.00")
    actual_allowed: Decimal = Decimal("0.00")
    shortfall: Decimal = Decimal("0.00")


@dataclass
class AuditResult:
    lines: list[LineResult]
    payers: list[PayerSummary]
    claims: list[ClaimSummary]

    @property
    def total_shortfall(self) -> Decimal:
        return money(sum((p.total_shortfall for p in self.payers), Decimal("0")))

    @property
    def underpaid_lines(self) -> list[LineResult]:
        return [r for r in self.lines if r.status == UNDERPAID]

    def status_counts(self) -> Counter:
        return Counter(r.status for r in self.lines)


def audit_line(line: PaymentLine, rates: RateSheet, cfg: AuditConfig) -> LineResult:
    actual = line.effective_allowed
    if line.paid == 0 and actual == 0:
        # Zero allowed, zero paid: a denial. That's a separate (appeal) workflow,
        # so it is reported but never counted as an underpayment.
        return LineResult(line, DENIED, actual_allowed=actual)

    rate = rates.lookup(line.payer, line.cpt_code, line.modifier, line.service_date)
    if rate is None:
        return LineResult(line, NO_RATE, actual_allowed=actual)

    expected = money(rate * line.units)
    if cfg.lesser_of_billed and line.billed > 0:
        expected = min(expected, line.billed)
    variance = money(expected - actual)
    threshold = max(cfg.tolerance_abs, money(expected * cfg.tolerance_pct))

    if variance > threshold:
        status, shortfall = UNDERPAID, variance
    elif variance < -threshold:
        status, shortfall = OVERPAID, Decimal("0.00")
    else:
        status, shortfall = OK, Decimal("0.00")
    return LineResult(line, status, rate, expected, actual, shortfall, variance)


def run_audit(payments: list[PaymentLine], rates: RateSheet,
              cfg: Optional[AuditConfig] = None) -> AuditResult:
    cfg = cfg or AuditConfig()
    results = [audit_line(p, rates, cfg) for p in payments]

    payers: "OrderedDict[str, PayerSummary]" = OrderedDict()
    claims: "OrderedDict[tuple[str, str], ClaimSummary]" = OrderedDict()
    code_shortfall: dict[str, Counter] = {}

    for r in results:
        ln = r.line
        ps = payers.setdefault(ln.payer, PayerSummary(ln.payer))
        ps.lines += 1
        cs = claims.setdefault((ln.payer, ln.claim_id), ClaimSummary(
            ln.claim_id, ln.payer, ln.service_date.isoformat() if ln.service_date else ""))
        cs.lines += 1
        cs.paid += ln.paid

        if r.status == DENIED:
            ps.denied_lines += 1
            continue
        if r.status == NO_RATE:
            ps.no_rate_lines += 1
            continue
        ps.lines_with_rate += 1
        ps.expected_allowed += r.expected_allowed
        ps.actual_allowed += r.actual_allowed
        cs.expected_allowed += r.expected_allowed
        cs.actual_allowed += r.actual_allowed
        if r.status == OVERPAID:
            ps.overpaid_lines += 1
        if r.status == UNDERPAID:
            ps.underpaid_lines += 1
            ps.total_shortfall += r.shortfall
            cs.underpaid_lines += 1
            cs.shortfall += r.shortfall
            code_shortfall.setdefault(ln.payer, Counter())[ln.cpt_code] += r.shortfall

    for claim in claims.values():
        if claim.underpaid_lines:
            payers[claim.payer].claims_underpaid += 1
    for payer, ps in payers.items():
        ps.top_codes = [(c, money(v)) for c, v in code_shortfall.get(payer, Counter()).most_common(3)]

    payer_list = sorted(payers.values(), key=lambda p: p.total_shortfall, reverse=True)
    claim_list = sorted(claims.values(), key=lambda c: (-c.shortfall, c.claim_id))
    return AuditResult(results, payer_list, claim_list)
