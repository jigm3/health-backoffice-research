"""Readers for payment data (X12 835 or simplified CSV) and contract rate sheets."""
from __future__ import annotations

import csv
from dataclasses import dataclass
from datetime import date, datetime
from decimal import Decimal
from pathlib import Path
from typing import Iterable, Optional

from .models import Adjustment, PaymentLine, money, normalize_payer


class InputError(ValueError):
    """Raised for malformed input files, with a message meant for humans."""


# --------------------------------------------------------------------------- dates

def parse_date(text: str) -> Optional[date]:
    text = (text or "").strip()
    if not text:
        return None
    for fmt in ("%Y-%m-%d", "%Y%m%d", "%m/%d/%Y"):
        try:
            return datetime.strptime(text, fmt).date()
        except ValueError:
            continue
    raise InputError(f"Unrecognised date {text!r} (use YYYY-MM-DD)")


# --------------------------------------------------------------------------- CSV payments

PAYMENT_REQUIRED = ("claim_id", "payer", "cpt_code", "paid_amount")


def _read_csv(path: Path, required: Iterable[str]) -> list[dict[str, str]]:
    with open(path, newline="", encoding="utf-8-sig") as fh:
        reader = csv.DictReader(fh)
        if reader.fieldnames is None:
            raise InputError(f"{path}: file is empty")
        headers = {h.strip().lower() for h in reader.fieldnames}
        missing = [c for c in required if c not in headers]
        if missing:
            raise InputError(f"{path}: missing required column(s): {', '.join(missing)}")
        rows = []
        for raw in reader:
            rows.append({(k or "").strip().lower(): (v or "").strip() for k, v in raw.items()})
        return rows


def load_payments_csv(path: str | Path) -> list[PaymentLine]:
    """Simplified CSV, one row per service line.

    Required: claim_id, payer, cpt_code, paid_amount
    Optional: line_id, service_date, modifier, units, billed_amount, allowed_amount,
              patient_responsibility, adjustment_codes (e.g. "CO-45 PR-2")
    """
    path = Path(path)
    lines = []
    for i, row in enumerate(_read_csv(path, PAYMENT_REQUIRED), start=2):
        try:
            allowed_txt = row.get("allowed_amount", "")
            adjustments = []
            for code in row.get("adjustment_codes", "").split():
                group, _, reason = code.partition("-")
                adjustments.append(Adjustment(group, reason, Decimal("0.00")))
            lines.append(PaymentLine(
                claim_id=row["claim_id"],
                payer=row["payer"],
                cpt_code=row["cpt_code"],
                modifier=row.get("modifier", ""),
                units=Decimal(row.get("units") or "1"),
                service_date=parse_date(row.get("service_date", "")),
                billed=money(row.get("billed_amount")),
                paid=money(row["paid_amount"]),
                allowed=money(allowed_txt) if allowed_txt else None,
                patient_responsibility=money(row.get("patient_responsibility")),
                adjustments=adjustments,
                line_id=row.get("line_id", ""),
            ))
        except (ArithmeticError, InputError) as exc:
            raise InputError(f"{path}: row {i}: {exc}") from exc
    return lines


# --------------------------------------------------------------------------- X12 835

def _split_segments(text: str) -> tuple[list[list[str]], str]:
    """Split raw X12 into segments of elements, using the delimiters declared in ISA."""
    text = text.lstrip()
    if not text.startswith("ISA") or len(text) < 106:
        raise InputError("Not an X12 file: expected it to start with an ISA segment")
    element_sep = text[3]
    component_sep = text[104]
    segment_term = text[105]
    segments = []
    for raw in text.split(segment_term):
        raw = raw.strip("\r\n \t")
        if raw:
            segments.append(raw.split(element_sep))
    return segments, component_sep


def _el(seg: list[str], idx: int) -> str:
    return seg[idx] if len(seg) > idx else ""


def parse_835(text: str) -> list[PaymentLine]:
    """Parse the service-line payment detail out of an X12 835 remittance.

    Handles the segments needed for a contract-rate audit:
      N1*PR (payer), CLP (claim), DTM*232/472 (dates), SVC (service line),
      CAS (adjustments), AMT*B6 (allowed), REF*6R (line control number).
    Multiple ST/SE transactions (e.g. one per payer) in one file are supported.
    Claim-level CAS segments are ignored: the audit works at line level.
    """
    segments, comp = _split_segments(text)
    if not any(s[0] == "ST" and _el(s, 1) == "835" for s in segments):
        raise InputError("X12 file contains no 835 transaction (ST*835)")

    lines: list[PaymentLine] = []
    payer = ""
    claim_id = ""
    claim_date: Optional[date] = None
    current: Optional[PaymentLine] = None

    def flush():
        nonlocal current
        if current is not None:
            if current.service_date is None:
                current.service_date = claim_date
            lines.append(current)
            current = None

    for seg in segments:
        tag = seg[0]
        if tag == "ST":
            flush()
            payer, claim_id, claim_date = "", "", None
        elif tag == "N1" and _el(seg, 1) == "PR":
            payer = _el(seg, 2)
        elif tag == "CLP":
            flush()
            claim_id = _el(seg, 1)
            claim_date = None
        elif tag == "DTM" and _el(seg, 1) in ("232", "472"):
            d = parse_date(_el(seg, 2))
            if _el(seg, 1) == "472" and current is not None:
                current.service_date = d
            elif _el(seg, 1) == "232":
                claim_date = d
        elif tag == "SVC":
            flush()
            if not claim_id:
                raise InputError("SVC segment found before any CLP claim segment")
            proc = _el(seg, 1).split(comp)
            code = proc[1] if len(proc) > 1 else proc[0]
            modifiers = [m for m in proc[2:6] if m]
            units_txt = _el(seg, 5)
            current = PaymentLine(
                claim_id=claim_id,
                payer=payer,
                cpt_code=code,
                modifier=modifiers[0] if modifiers else "",
                billed=money(_el(seg, 2)),
                paid=money(_el(seg, 3)),
                units=Decimal(units_txt) if units_txt else Decimal("1"),
            )
        elif tag == "CAS" and current is not None:
            group = _el(seg, 1)
            # Up to six (reason, amount, quantity) triplets follow the group code.
            for start in range(2, len(seg), 3):
                reason, amount = _el(seg, start), _el(seg, start + 1)
                if not reason:
                    continue
                adj = Adjustment(group, reason, money(amount))
                current.adjustments.append(adj)
                if group == "PR":
                    current.patient_responsibility = money(
                        current.patient_responsibility + adj.amount)
        elif tag == "AMT" and _el(seg, 1) == "B6" and current is not None:
            current.allowed = money(_el(seg, 2))
        elif tag == "REF" and _el(seg, 1) == "6R" and current is not None:
            current.line_id = _el(seg, 2)
        elif tag in ("SE", "GE", "IEA", "PLB"):
            flush()
    flush()
    return lines


def load_payments(path: str | Path) -> list[PaymentLine]:
    """Auto-detect 835 vs CSV by content."""
    path = Path(path)
    head = path.read_text(encoding="utf-8-sig", errors="replace")
    if head.lstrip().startswith("ISA"):
        return parse_835(head)
    return load_payments_csv(path)


# --------------------------------------------------------------------------- contract rates

RATE_REQUIRED = ("payer", "cpt_code", "contracted_rate")


@dataclass
class Rate:
    payer_key: str
    cpt_code: str
    modifier: str
    rate: Decimal
    start: Optional[date]
    end: Optional[date]

    def covers(self, d: Optional[date]) -> bool:
        if d is None:
            return True  # undated line: any rate row is a candidate
        if self.start and d < self.start:
            return False
        if self.end and d > self.end:
            return False
        return True


class RateSheet:
    """Contracted rates, looked up by payer + CPT (+ modifier) + date of service."""

    def __init__(self, rates: list[Rate]):
        self._by_key: dict[tuple[str, str, str], list[Rate]] = {}
        for r in rates:
            self._by_key.setdefault((r.payer_key, r.cpt_code, r.modifier), []).append(r)

    def __len__(self) -> int:
        return sum(len(v) for v in self._by_key.values())

    def lookup(self, payer: str, cpt: str, modifier: str = "",
               service_date: Optional[date] = None) -> Optional[Decimal]:
        """Exact modifier match first, then the code's base (no-modifier) rate.

        With no service date, the most recent rate row is used.
        """
        key = normalize_payer(payer)
        for mod in ([modifier.upper(), ""] if modifier else [""]):
            candidates = self._by_key.get((key, cpt, mod), [])
            if service_date is not None:
                candidates = [r for r in candidates if r.covers(service_date)]
            if candidates:
                best = max(candidates, key=lambda r: r.start or date.min)
                return best.rate
        return None


def load_contract_rates(path: str | Path) -> RateSheet:
    """CSV columns: payer, cpt_code, contracted_rate
    Optional: modifier, effective_start, effective_end (YYYY-MM-DD, inclusive)."""
    path = Path(path)
    rates = []
    for i, row in enumerate(_read_csv(path, RATE_REQUIRED), start=2):
        try:
            rates.append(Rate(
                payer_key=normalize_payer(row["payer"]),
                cpt_code=row["cpt_code"],
                modifier=row.get("modifier", "").upper(),
                rate=money(row["contracted_rate"]),
                start=parse_date(row.get("effective_start", "")),
                end=parse_date(row.get("effective_end", "")),
            ))
        except (ArithmeticError, InputError) as exc:
            raise InputError(f"{path}: row {i}: {exc}") from exc
    if not rates:
        raise InputError(f"{path}: no contract rates found")
    return RateSheet(rates)
