"""Tests for the underpayment audit prototype. Run: python -m pytest -q"""
from __future__ import annotations

import csv
import json
import subprocess
import sys
from datetime import date
from decimal import Decimal
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from underpayment_audit.audit import (  # noqa: E402
    DENIED, NO_RATE, OK, OVERPAID, UNDERPAID, AuditConfig, audit_line, run_audit)
from underpayment_audit.models import PaymentLine, money  # noqa: E402
from underpayment_audit.parsers import (  # noqa: E402
    InputError, load_contract_rates, load_payments, load_payments_csv, parse_835)
from underpayment_audit.report import render_html, write_report  # noqa: E402

D = Decimal


# ----------------------------------------------------------------- fixtures

RATES_CSV = """payer,cpt_code,modifier,contracted_rate,effective_start,effective_end
Test Payer,99213,,100.00,2025-01-01,2025-12-31
Test Payer,99213,,110.00,2026-01-01,
Test Payer,99214,,150.00,,
Test Payer,99214,95,140.00,,
Test Payer,97110,,30.00,,
Other Payer,99213,,90.00,,
"""


@pytest.fixture
def rates(tmp_path):
    p = tmp_path / "rates.csv"
    p.write_text(RATES_CSV)
    return load_contract_rates(p)


def line(**kw) -> PaymentLine:
    base = dict(claim_id="C1", payer="Test Payer", cpt_code="99213", paid=D("0"),
                billed=D("300.00"), service_date=date(2026, 3, 1))
    base.update(kw)
    for k in ("paid", "billed", "allowed", "patient_responsibility"):
        if k in base and base[k] is not None:
            base[k] = money(base[k])
    return PaymentLine(**base)


def _isa(elem="*", comp=":", term="~") -> str:
    s = (f"ISA{elem}00{elem}{' ' * 10}{elem}00{elem}{' ' * 10}{elem}ZZ{elem}{'SENDER'.ljust(15)}"
         f"{elem}ZZ{elem}{'RECEIVER'.ljust(15)}{elem}261209{elem}1200{elem}^{elem}00501{elem}"
         f"000000001{elem}0{elem}T{elem}{comp}{term}")
    assert len(s) == 106
    return s


SAMPLE_835 = _isa() + "\n" + "\n".join([
    "GS*HP*SENDER*RECEIVER*20261209*1200*1*X*005010X221A1~",
    "ST*835*0001~",
    "BPR*I*163.00*C*ACH~",
    "N1*PR*Test Payer~",
    "CLP*CLAIM1*1*450.00*163.00*45.00*12*PCN1~",
    "NM1*QC*1*SYNTHETIC*PATIENT~",
    "DTM*232*20260301~",
    "SVC*HC:99213:25*200.00*80.00**1~",
    "DTM*472*20260302~",
    "CAS*CO*45*100.00~",
    "CAS*PR*3*20.00~",
    "REF*6R*LINE1~",
    "AMT*B6*100.00~",
    "SVC*HC:97110*250.00*83.00**3~",
    "CAS*CO*45*142.00~",
    "CAS*PR*1*15.00**2*10.00~",
    "SE*15*0001~",
    "ST*835*0002~",
    "N1*PR*Other Payer~",
    "CLP*CLAIM2*4*200.00*0.00*0.00*12*PCN2~",
    "DTM*232*20260310~",
    "SVC*HC:99213*200.00*0.00**1~",
    "CAS*CO*197*200.00~",
    "SE*7*0002~",
    "GE*2*1~",
    "IEA*1*000000001~",
])


# ----------------------------------------------------------------- rate sheet

def test_rate_lookup_uses_effective_dates(rates):
    assert rates.lookup("Test Payer", "99213", "", date(2025, 6, 1)) == D("100.00")
    assert rates.lookup("Test Payer", "99213", "", date(2026, 6, 1)) == D("110.00")


def test_rate_lookup_without_date_uses_latest(rates):
    assert rates.lookup("Test Payer", "99213") == D("110.00")


def test_rate_lookup_modifier_specific_then_fallback(rates):
    assert rates.lookup("Test Payer", "99214", "95") == D("140.00")
    assert rates.lookup("Test Payer", "99214", "25") == D("150.00")   # falls back to base


def test_rate_lookup_payer_name_is_normalized(rates):
    assert rates.lookup("  test   PAYER ", "99214") == D("150.00")


def test_rate_lookup_missing(rates):
    assert rates.lookup("Test Payer", "99999") is None
    assert rates.lookup("Unknown Payer", "99213") is None
    assert rates.lookup("Test Payer", "99213", "", date(2024, 1, 1)) is None


def test_rate_sheet_missing_column(tmp_path):
    p = tmp_path / "bad.csv"
    p.write_text("payer,cpt_code\nX,99213\n")
    with pytest.raises(InputError, match="contracted_rate"):
        load_contract_rates(p)


# ----------------------------------------------------------------- line audit

@pytest.mark.parametrize("kw,status,shortfall", [
    (dict(paid="88.00", patient_responsibility="22.00"), OK, "0.00"),             # exactly 110
    (dict(paid="80.00", patient_responsibility="20.00"), UNDERPAID, "10.00"),     # 100 vs 110
    (dict(paid="109.60"), OK, "0.00"),                                            # within $0.50
    (dict(paid="120.00"), OVERPAID, "0.00"),
    (dict(paid="0", patient_responsibility="110.00"), OK, "0.00"),                # deductible, not denial
    (dict(paid="0"), DENIED, "0.00"),
    (dict(cpt_code="12345", paid="50.00"), NO_RATE, "0.00"),
    (dict(paid="50.00", allowed="100.00", patient_responsibility="50.00"), UNDERPAID, "10.00"),
])
def test_audit_line_statuses(rates, kw, status, shortfall):
    r = audit_line(line(**kw), rates, AuditConfig())
    assert r.status == status
    assert r.shortfall == D(shortfall)


def test_reported_allowed_beats_reconstruction(rates):
    # Allowed 110 reported, paid+PR would only be 100 (e.g. a withhold): use reported value.
    r = audit_line(line(paid="80.00", patient_responsibility="20.00", allowed="110.00"), rates, AuditConfig())
    assert r.status == OK


def test_units_multiply_rate(rates):
    r = audit_line(line(cpt_code="97110", units=D("3"), paid="60.00"), rates, AuditConfig())
    assert r.expected_allowed == D("90.00")
    assert r.shortfall == D("30.00")


def test_lesser_of_billed(rates):
    # Billed $95 < contract $110: payer only owes $95.
    r = audit_line(line(billed="95.00", paid="95.00"), rates, AuditConfig())
    assert r.status == OK
    r = audit_line(line(billed="95.00", paid="95.00"), rates, AuditConfig(lesser_of_billed=False))
    assert r.status == UNDERPAID and r.shortfall == D("15.00")


def test_tolerance_pct(rates):
    cfg = AuditConfig(tolerance_abs=D("0"), tolerance_pct=D("0.05"))   # 5% of 110 = 5.50
    assert audit_line(line(paid="105.00"), rates, cfg).status == OK
    assert audit_line(line(paid="104.00"), rates, cfg).status == UNDERPAID


def test_old_fee_schedule_detected_by_date(rates):
    # Paid the 2025 rate on a 2026 date of service.
    r = audit_line(line(paid="100.00", service_date=date(2026, 2, 1)), rates, AuditConfig())
    assert r.status == UNDERPAID and r.shortfall == D("10.00")
    r = audit_line(line(paid="100.00", service_date=date(2025, 2, 1)), rates, AuditConfig())
    assert r.status == OK


# ----------------------------------------------------------------- summaries

def test_run_audit_rollups(rates):
    payments = [
        line(claim_id="A", paid="100.00"),                          # under 10
        line(claim_id="A", cpt_code="97110", units=D("2"), paid="40.00"),  # under 20
        line(claim_id="B", paid="110.00"),                          # ok
        line(claim_id="C", paid="0"),                               # denied
        line(claim_id="D", payer="Other Payer", paid="85.00"),      # under 5
    ]
    res = run_audit(payments, rates)
    assert res.total_shortfall == D("35.00")
    tp = {p.payer: p for p in res.payers}
    assert tp["Test Payer"].total_shortfall == D("30.00")
    assert tp["Test Payer"].underpaid_lines == 2
    assert tp["Test Payer"].claims_underpaid == 1
    assert tp["Test Payer"].denied_lines == 1
    assert tp["Test Payer"].lines_with_rate == 3
    assert res.payers[0].payer == "Test Payer"            # sorted by shortfall
    assert res.claims[0].claim_id == "A" and res.claims[0].shortfall == D("30.00")
    # Claim expected/actual compare only lines that have a contract rate.
    a = res.claims[0]
    assert a.expected_allowed - a.actual_allowed == a.shortfall
    assert tp["Test Payer"].top_codes[0] == ("97110", D("20.00"))


# ----------------------------------------------------------------- 835 parsing

def test_parse_835_lines():
    lines = parse_835(SAMPLE_835)
    assert len(lines) == 3
    a, b, c = lines
    assert (a.claim_id, a.payer, a.cpt_code, a.modifier) == ("CLAIM1", "Test Payer", "99213", "25")
    assert a.billed == D("200.00") and a.paid == D("80.00")
    assert a.allowed == D("100.00") and a.patient_responsibility == D("20.00")
    assert a.service_date == date(2026, 3, 2)                 # line-level DTM*472
    assert a.line_id == "LINE1"
    assert a.adjustment_codes == "CO-45 PR-3"
    # Multiple CAS triplets in one segment; units; falls back to claim DTM*232 date.
    assert b.units == D("3") and b.patient_responsibility == D("25.00")
    assert b.allowed is None and b.effective_allowed == D("108.00")
    assert b.service_date == date(2026, 3, 1)
    assert [x.code for x in b.adjustments] == ["CO-45", "PR-1", "PR-2"]
    # New ST resets payer.
    assert c.payer == "Other Payer" and c.paid == D("0.00")


def test_parse_835_custom_delimiters():
    text = SAMPLE_835.replace("*", "|").replace("~", "\n").replace("HC:", "HC>").replace("99213:25", "99213>25")
    # Rebuild ISA with the new delimiters (component separator '>', terminator newline).
    body = text.split("\n", 1)[1]
    lines = parse_835(_isa("|", ">", "\n") + body)
    assert len(lines) == 3 and lines[0].modifier == "25"


def test_parse_835_rejects_non_x12():
    with pytest.raises(InputError):
        parse_835("claim_id,payer\n")


def test_835_audit_end_to_end(tmp_path, rates):
    p = tmp_path / "remit.835"
    p.write_text(SAMPLE_835)
    res = run_audit(load_payments(p), rates)
    statuses = [r.status for r in res.lines]
    # Line 1: allowed 100 vs 110. Line 2: 3 x $30 = $90 vs allowed 108. Line 3: denied.
    assert statuses == [UNDERPAID, OVERPAID, DENIED]
    assert res.lines[0].shortfall == D("10.00")


# ----------------------------------------------------------------- CSV payments

def test_payments_csv(tmp_path):
    p = tmp_path / "pay.csv"
    p.write_text("claim_id,payer,cpt_code,paid_amount,units,service_date,billed_amount,"
                 "patient_responsibility,adjustment_codes\n"
                 "X1,Test Payer,97110,\"$1,000.50\",2,03/01/2026,200,10,CO-45 PR-1\n")
    [ln] = load_payments_csv(p)
    assert ln.paid == D("1000.50") and ln.units == D("2")
    assert ln.service_date == date(2026, 3, 1)
    assert ln.allowed is None and ln.effective_allowed == D("1010.50")
    assert ln.adjustment_codes == "CO-45 PR-1"


def test_payments_csv_missing_column(tmp_path):
    p = tmp_path / "pay.csv"
    p.write_text("claim_id,payer,cpt_code\nX1,P,99213\n")
    with pytest.raises(InputError, match="paid_amount"):
        load_payments_csv(p)


def test_payments_csv_bad_value_reports_row(tmp_path):
    p = tmp_path / "pay.csv"
    p.write_text("claim_id,payer,cpt_code,paid_amount\nX1,P,99213,abc\n")
    with pytest.raises(InputError, match="row 2"):
        load_payments_csv(p)


# ----------------------------------------------------------------- reports

def test_html_escapes_and_reports(tmp_path, rates):
    payments = [line(payer="Test Payer", claim_id="<script>", paid="100.00")]
    res = run_audit(payments, rates)
    html = render_html(res, {"payments": "a.csv", "rates": "r.csv"}, contingency_pct=D("25"))
    assert "<script>" not in html and "&lt;script&gt;" in html
    assert "$10.00" in html and "$2.50" in html          # shortfall and 25% fee
    paths = write_report(res, tmp_path, {"payments": "a", "rates": "r"})
    assert all(p.exists() for p in paths.values())
    rows = list(csv.DictReader(open(paths["payers"])))
    assert rows[0]["total_shortfall"] == "10.00"


# ----------------------------------------------------------------- synthetic sample data

SAMPLE = ROOT / "sample_data"


@pytest.mark.parametrize("fname", ["payments.csv", "payments.835"])
def test_sample_data_matches_answer_key(fname):
    key = json.loads((SAMPLE / "answer_key.json").read_text())
    res = run_audit(load_payments(SAMPLE / fname), load_contract_rates(SAMPLE / "contract_rates.csv"))
    assert len(res.underpaid_lines) == key["underpaid_lines"]
    assert res.total_shortfall == D(key["total_shortfall"])
    assert {p.payer: f"{money(p.total_shortfall):.2f}" for p in res.payers
            if p.total_shortfall} == key["by_payer"]
    assert res.status_counts()[DENIED] == key["denied_lines"]


def test_csv_and_835_agree_line_by_line():
    rates = load_contract_rates(SAMPLE / "contract_rates.csv")
    a = run_audit(load_payments(SAMPLE / "payments.csv"), rates).lines
    b = run_audit(load_payments(SAMPLE / "payments.835"), rates).lines
    key = lambda r: r.line.line_id  # noqa: E731  (835 groups lines by payer; CSV doesn't)
    assert [(r.line.line_id, r.status, r.shortfall) for r in sorted(a, key=key)] == \
           [(r.line.line_id, r.status, r.shortfall) for r in sorted(b, key=key)]


def test_cli_end_to_end(tmp_path):
    out = tmp_path / "out"
    proc = subprocess.run(
        [sys.executable, "-m", "underpayment_audit", "--payments", str(SAMPLE / "payments.835"),
         "--rates", str(SAMPLE / "contract_rates.csv"), "--out", str(out), "--contingency-pct", "25"],
        cwd=ROOT, capture_output=True, text=True)
    assert proc.returncode == 0, proc.stderr
    assert "Total shortfall" in proc.stdout
    for name in ("line_findings.csv", "claim_summary.csv", "payer_summary.csv", "report.html"):
        assert (out / name).exists()


def test_cli_bad_input_exits_2(tmp_path):
    bad = tmp_path / "bad.csv"
    bad.write_text("nope\n1\n")
    proc = subprocess.run(
        [sys.executable, "-m", "underpayment_audit", "--payments", str(bad),
         "--rates", str(SAMPLE / "contract_rates.csv"), "--out", str(tmp_path / "o")],
        cwd=ROOT, capture_output=True, text=True)
    assert proc.returncode == 2 and "error:" in proc.stderr
