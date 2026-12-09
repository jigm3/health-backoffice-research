"""Command line entry point: python -m underpayment_audit --payments ... --rates ..."""
from __future__ import annotations

import argparse
import sys
from decimal import Decimal, InvalidOperation
from pathlib import Path

from .audit import AuditConfig, run_audit
from .models import money
from .parsers import InputError, load_contract_rates, load_payments
from .report import write_report


def _dec(text: str) -> Decimal:
    try:
        return Decimal(text)
    except InvalidOperation:
        raise argparse.ArgumentTypeError(f"not a number: {text!r}")


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="underpayment_audit",
        description="Flag claims paid below the contracted rate (835 or CSV remittance vs. a rate sheet).")
    p.add_argument("--payments", required=True, help="X12 835 file or simplified payments CSV")
    p.add_argument("--rates", required=True, help="contract rate sheet CSV")
    p.add_argument("--out", default="output", help="output directory (default: ./output)")
    p.add_argument("--tolerance", type=_dec, default=Decimal("0.50"),
                   help="ignore shortfalls at or below this many dollars per line (default 0.50)")
    p.add_argument("--tolerance-pct", type=_dec, default=Decimal("0"),
                   help="also ignore shortfalls at or below this %% of expected (default 0)")
    p.add_argument("--no-lesser-of-billed", action="store_true",
                   help="don't cap expected payment at billed charges")
    p.add_argument("--contingency-pct", type=_dec, default=None,
                   help="show the fee a contingency recovery service would earn, e.g. 25")
    return p


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        payments = load_payments(args.payments)
        rates = load_contract_rates(args.rates)
    except (InputError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    if not payments:
        print("error: no service lines found in payments file", file=sys.stderr)
        return 2

    cfg = AuditConfig(tolerance_abs=args.tolerance,
                      tolerance_pct=args.tolerance_pct / 100,
                      lesser_of_billed=not args.no_lesser_of_billed)
    result = run_audit(payments, rates, cfg)
    paths = write_report(result, Path(args.out),
                         {"payments": Path(args.payments).name, "rates": Path(args.rates).name},
                         args.contingency_pct)

    counts = result.status_counts()
    print(f"Audited {len(result.lines)} lines on {len(result.claims)} claims "
          f"across {len(result.payers)} payers.")
    print(f"Underpaid lines: {counts['UNDERPAID']}   Total shortfall: ${result.total_shortfall:,.2f}")
    for p in result.payers:
        print(f"  {p.payer:<28} {p.underpaid_lines:>4} lines  ${money(p.total_shortfall):>10,.2f}")
    print("Wrote: " + ", ".join(str(v) for v in paths.values()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
