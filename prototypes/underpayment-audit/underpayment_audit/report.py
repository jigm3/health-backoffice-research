"""Write the audit as CSV files plus one self-contained HTML page."""
from __future__ import annotations

import csv
from datetime import datetime
from decimal import Decimal
from html import escape
from pathlib import Path
from typing import Optional

from .audit import AuditResult, UNDERPAID, OK, OVERPAID, DENIED, NO_RATE
from .models import money


def _fmt(d: Optional[Decimal]) -> str:
    return "" if d is None else f"{d:.2f}"


def _usd(d: Decimal) -> str:
    return f"${d:,.2f}"


def write_csvs(result: AuditResult, out_dir: Path) -> dict[str, Path]:
    out_dir.mkdir(parents=True, exist_ok=True)
    paths = {
        "lines": out_dir / "line_findings.csv",
        "claims": out_dir / "claim_summary.csv",
        "payers": out_dir / "payer_summary.csv",
    }
    with open(paths["lines"], "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["claim_id", "line_id", "payer", "service_date", "cpt_code", "modifier",
                    "units", "billed", "paid", "patient_responsibility", "actual_allowed",
                    "contracted_rate", "expected_allowed", "shortfall", "status",
                    "adjustment_codes"])
        for r in result.lines:
            ln = r.line
            w.writerow([ln.claim_id, ln.line_id, ln.payer,
                        ln.service_date.isoformat() if ln.service_date else "",
                        ln.cpt_code, ln.modifier, ln.units, _fmt(ln.billed), _fmt(ln.paid),
                        _fmt(ln.patient_responsibility), _fmt(r.actual_allowed),
                        _fmt(r.contracted_rate), _fmt(r.expected_allowed), _fmt(r.shortfall),
                        r.status, ln.adjustment_codes])
    with open(paths["claims"], "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["claim_id", "payer", "service_date", "lines", "underpaid_lines",
                    "paid", "expected_allowed_rated_lines", "actual_allowed_rated_lines", "shortfall"])
        for c in result.claims:
            w.writerow([c.claim_id, c.payer, c.service_date, c.lines, c.underpaid_lines,
                        _fmt(money(c.paid)), _fmt(money(c.expected_allowed)),
                        _fmt(money(c.actual_allowed)), _fmt(money(c.shortfall))])
    with open(paths["payers"], "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["payer", "lines", "lines_with_contract_rate", "underpaid_lines",
                    "underpaid_pct", "claims_underpaid", "overpaid_lines", "denied_lines",
                    "no_contract_rate_lines", "expected_allowed", "actual_allowed",
                    "total_shortfall", "top_underpaid_codes"])
        for p in result.payers:
            w.writerow([p.payer, p.lines, p.lines_with_rate, p.underpaid_lines,
                        p.underpaid_rate, p.claims_underpaid, p.overpaid_lines,
                        p.denied_lines, p.no_rate_lines, _fmt(money(p.expected_allowed)),
                        _fmt(money(p.actual_allowed)), _fmt(money(p.total_shortfall)),
                        "; ".join(f"{c} ({_usd(v)})" for c, v in p.top_codes)])
    return paths


_CSS = """
body{font:15px/1.5 system-ui,-apple-system,Segoe UI,sans-serif;color:#1d2433;margin:0;background:#f6f7f9}
main{max-width:1080px;margin:0 auto;padding:32px 24px 64px}
h1{font-size:24px;margin:0 0 4px}h2{font-size:18px;margin:36px 0 10px}
.sub{color:#5b6475;margin:0 0 24px}
.banner{background:#fff4d6;border:1px solid #e9cf7d;border-radius:6px;padding:10px 14px;margin-bottom:24px;font-size:14px}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(190px,1fr));gap:12px}
.card{background:#fff;border:1px solid #dde1e8;border-radius:8px;padding:14px 16px}
.card .k{font-size:13px;color:#5b6475}.card .v{font-size:24px;font-weight:600;font-variant-numeric:tabular-nums}
table{border-collapse:collapse;width:100%;background:#fff;border:1px solid #dde1e8;font-size:14px}
th,td{padding:7px 10px;border-bottom:1px solid #eceef2;text-align:left}
th{background:#f0f2f5;font-weight:600}
td.n,th.n{text-align:right;font-variant-numeric:tabular-nums}
.bar{height:8px;background:#c2410c;border-radius:4px;min-width:2px}
.tag{font-size:12px;padding:1px 6px;border-radius:4px;background:#eceef2}
.tag.UNDERPAID{background:#fde2d3;color:#9a3412}.tag.DENIED{background:#e5e7eb}
.note{color:#5b6475;font-size:13px}
"""


def render_html(result: AuditResult, sources: dict[str, str],
                contingency_pct: Optional[Decimal] = None, top_n: int = 25) -> str:
    counts = result.status_counts()
    total = result.total_shortfall
    n_claims_under = sum(1 for c in result.claims if c.underpaid_lines)
    max_short = max((p.total_shortfall for p in result.payers), default=Decimal("0")) or Decimal("1")

    cards = [
        ("Total shortfall vs. contract", _usd(total)),
        ("Underpaid lines", f"{counts[UNDERPAID]} of {len(result.lines)}"),
        ("Claims with an underpayment", f"{n_claims_under} of {len(result.claims)}"),
        ("Denied / no contract rate", f"{counts[DENIED]} / {counts[NO_RATE]}"),
    ]
    if contingency_pct is not None:
        fee = money(total * contingency_pct / 100)
        cards.append((f"Fee at {contingency_pct}% contingency (if fully recovered)", _usd(fee)))

    h = []
    h.append(f"<!DOCTYPE html><html lang='en'><head><meta charset='utf-8'>"
             f"<meta name='viewport' content='width=device-width,initial-scale=1'>"
             f"<title>Underpayment audit</title><style>{_CSS}</style></head><body><main>")
    h.append("<h1>Underpayment audit</h1>")
    h.append(f"<p class='sub'>Generated {escape(datetime.now().strftime('%Y-%m-%d %H:%M'))} · "
             f"payments: {escape(sources.get('payments', ''))} · "
             f"rates: {escape(sources.get('rates', ''))}</p>")
    h.append("<div class='banner'>Prototype output. Shortfall = contracted allowed amount "
             "(lesser of billed charge and rate × units) minus the payer's allowed amount. "
             "Part of any recovery may be owed by the patient (coinsurance), not the payer. "
             "Verify each finding against the actual contract before appealing.</div>")
    h.append("<div class='cards'>" + "".join(
        f"<div class='card'><div class='k'>{escape(k)}</div><div class='v'>{escape(v)}</div></div>"
        for k, v in cards) + "</div>")

    h.append("<h2>By payer</h2><table><thead><tr><th>Payer</th><th class='n'>Lines w/ rate</th>"
             "<th class='n'>Underpaid lines</th><th class='n'>% underpaid</th>"
             "<th class='n'>Shortfall</th><th style='width:22%'></th><th>Top codes by shortfall</th>"
             "</tr></thead><tbody>")
    for p in result.payers:
        width = float(p.total_shortfall / max_short * 100) if p.total_shortfall else 0
        h.append(f"<tr><td>{escape(p.payer)}</td><td class='n'>{p.lines_with_rate}</td>"
                 f"<td class='n'>{p.underpaid_lines}</td><td class='n'>{p.underpaid_rate}%</td>"
                 f"<td class='n'>{_usd(money(p.total_shortfall))}</td>"
                 f"<td><div class='bar' style='width:{width:.1f}%'></div></td>"
                 f"<td>{escape(', '.join(f'{c} ({_usd(v)})' for c, v in p.top_codes)) or '—'}</td></tr>")
    h.append("</tbody></table>")

    worst = [c for c in result.claims if c.underpaid_lines][:top_n]
    h.append(f"<h2>Top {len(worst)} underpaid claims</h2>")
    if worst:
        h.append("<table><thead><tr><th>Claim</th><th>Payer</th><th>Service date</th>"
                 "<th class='n'>Lines underpaid</th><th class='n'>Expected allowed</th>"
                 "<th class='n'>Actual allowed</th><th class='n'>Shortfall</th></tr></thead><tbody>")
        for c in worst:
            h.append(f"<tr><td>{escape(c.claim_id)}</td><td>{escape(c.payer)}</td>"
                     f"<td>{escape(c.service_date)}</td>"
                     f"<td class='n'>{c.underpaid_lines} / {c.lines}</td>"
                     f"<td class='n'>{_usd(money(c.expected_allowed))}</td>"
                     f"<td class='n'>{_usd(money(c.actual_allowed))}</td>"
                     f"<td class='n'>{_usd(money(c.shortfall))}</td></tr>")
        h.append("</tbody></table>")
    else:
        h.append("<p>No underpaid claims found.</p>")

    h.append("<h2>Line status counts</h2><table><tbody>")
    labels = {UNDERPAID: "Paid below contract", OK: "Paid at contract (within tolerance)",
              OVERPAID: "Paid above contract", DENIED: "Denied / zero allowed (appeal workflow)",
              NO_RATE: "No contract rate on file for payer + code"}
    for status, label in labels.items():
        h.append(f"<tr><td><span class='tag {status}'>{status}</span> {escape(label)}</td>"
                 f"<td class='n'>{counts[status]}</td></tr>")
    h.append("</tbody></table>")
    h.append("<p class='note'>Full line-level detail: line_findings.csv · claim_summary.csv · "
             "payer_summary.csv</p></main></body></html>")
    return "\n".join(h)


def write_report(result: AuditResult, out_dir: Path, sources: dict[str, str],
                 contingency_pct: Optional[Decimal] = None) -> dict[str, Path]:
    paths = write_csvs(result, out_dir)
    paths["html"] = out_dir / "report.html"
    paths["html"].write_text(render_html(result, sources, contingency_pct), encoding="utf-8")
    return paths
