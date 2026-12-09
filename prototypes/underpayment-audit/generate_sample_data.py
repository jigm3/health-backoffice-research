#!/usr/bin/env python3
"""Generate SYNTHETIC sample data for the underpayment audit prototype.

Everything here is invented: the practice, the payers, the patients, the NPIs,
the rates and the claims. No real patient data is used or needed.

Writes to sample_data/:
  contract_rates.csv   contracted rates per payer + CPT (with effective dates)
  payments.csv         simplified remittance, one row per service line
  payments.835         the same remittance as an X12 835 file
  answer_key.json      the underpayments that were deliberately planted

Planted problems (the kind of thing a real audit finds):
  * Acme Health Plan keeps paying its 2025 fee schedule on 2026 dates of service.
  * Bluebird Mutual wrongly cuts E/M visits billed with modifier 25 by 50%.
  * Occasional one-off underpayments (5-20% short) at every payer.
  * Cedar Valley Health denies some lines (denials are NOT underpayments).
  * One code (97110) is missing from Bluebird's rate sheet -> NO_CONTRACT_RATE.
"""
from __future__ import annotations

import csv
import json
import random
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

SEED = 42
N_CLAIMS = 160
OUT = Path(__file__).resolve().parent / "sample_data"
TOLERANCE = Decimal("0.50")   # must match the tool's default --tolerance
CENT = Decimal("0.01")

# Invented "base" fee schedule (not any real payer's or Medicare's rates).
BASE = {
    "99202": 75, "99203": 115, "99204": 170, "99205": 225,
    "99212": 60, "99213": 95, "99214": 135, "99215": 190,
    "99395": 140, "36415": 8, "81002": 5, "87880": 18,
    "93000": 20, "90837": 145, "97110": 32,
}
EM_CODES = ["99202", "99203", "99204", "99205", "99212", "99213", "99214", "99215"]
ADDON_CODES = ["36415", "81002", "87880", "93000", "97110"]

PAYERS = {
    "Acme Health Plan": {"mult_2025": Decimal("1.05"), "mult_2026": Decimal("1.10"), "id": "SYN001"},
    "Bluebird Mutual": {"mult_2025": Decimal("1.00"), "mult_2026": Decimal("1.00"), "id": "SYN002"},
    "Cedar Valley Health": {"mult_2025": Decimal("1.15"), "mult_2026": Decimal("1.15"), "id": "SYN003"},
}
MISSING_RATES = {("Bluebird Mutual", "97110")}
START, END = date(2025, 11, 1), date(2026, 4, 30)
YEAR_SPLIT = date(2026, 1, 1)


def q(x) -> Decimal:
    return Decimal(x).quantize(CENT, rounding=ROUND_HALF_UP)


def contract_rate(payer: str, cpt: str, dos: date) -> Decimal:
    cfg = PAYERS[payer]
    mult = cfg["mult_2026"] if dos >= YEAR_SPLIT else cfg["mult_2025"]
    return q(Decimal(BASE[cpt]) * mult)


def write_rates():
    rows = []
    for payer, cfg in PAYERS.items():
        for cpt in BASE:
            if (payer, cpt) in MISSING_RATES:
                continue
            if cfg["mult_2025"] == cfg["mult_2026"]:
                rows.append([payer, cpt, "", q(Decimal(BASE[cpt]) * cfg["mult_2026"]), "2025-01-01", ""])
            else:
                rows.append([payer, cpt, "", q(Decimal(BASE[cpt]) * cfg["mult_2025"]), "2025-01-01", "2025-12-31"])
                rows.append([payer, cpt, "", q(Decimal(BASE[cpt]) * cfg["mult_2026"]), "2026-01-01", ""])
    with open(OUT / "contract_rates.csv", "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["payer", "cpt_code", "modifier", "contracted_rate", "effective_start", "effective_end"])
        w.writerows(rows)


def make_claims(rng: random.Random):
    """Return a list of claims; each claim has service lines with the true payment outcome."""
    claims = []
    days = (END - START).days
    payer_names = list(PAYERS)
    for n in range(1, N_CLAIMS + 1):
        payer = rng.choices(payer_names, weights=[45, 35, 20])[0]
        dos = START + timedelta(days=rng.randrange(days + 1))
        em = rng.choice(EM_CODES)
        codes = [(em, "25" if rng.random() < 0.35 else "", Decimal("1"))]
        for _ in range(rng.choice([0, 0, 1, 1, 2])):
            add = rng.choice(ADDON_CODES)
            if add not in [c for c, _, _ in codes]:
                units = Decimal(rng.choice([1, 2, 3])) if add == "97110" else Decimal("1")
                codes.append((add, "", units))
        if rng.random() < 0.08:
            codes.append(("90837", "", Decimal("1")))

        pr_mode = rng.choices(["copay", "coins", "deductible", "none"], weights=[40, 30, 10, 20])[0]
        lines = []
        for idx, (cpt, mod, units) in enumerate(codes, start=1):
            rate = contract_rate(payer, cpt, dos)
            contract_allowed = q(rate * units)
            billed = q(Decimal(BASE[cpt]) * 2 * units)
            if rng.random() < 0.03:                         # chargemaster below contract
                billed = q(contract_allowed * Decimal("0.90"))
            expected = min(contract_allowed, billed)
            allowed, reason = expected, None
            denied = False

            if payer == "Cedar Valley Health" and rng.random() < 0.10:
                denied, reason = True, rng.choice(["50", "197"])
            elif (payer, cpt) in MISSING_RATES:
                allowed = q(Decimal(BASE[cpt]) * Decimal("0.95") * units)
            elif payer == "Acme Health Plan" and dos >= YEAR_SPLIT and rng.random() < 0.45:
                allowed = min(q(Decimal(BASE[cpt]) * PAYERS[payer]["mult_2025"] * units), billed)
                reason = "stale 2025 fee schedule"
            elif payer == "Bluebird Mutual" and mod == "25" and rng.random() < 0.5:
                allowed = q(expected * Decimal("0.5"))
                reason = "modifier 25 E/M cut 50%"
            elif rng.random() < 0.10 and expected >= 40:
                allowed = q(expected * Decimal(str(rng.uniform(0.80, 0.95))))
                reason = "one-off underpayment"
            elif rng.random() < 0.01:
                allowed = q(expected * Decimal("1.05"))
                reason = "overpayment"

            if denied:
                paid, pr, pr_code, allowed = Decimal("0.00"), Decimal("0.00"), None, Decimal("0.00")
            else:
                if pr_mode == "copay" and idx == 1:
                    pr, pr_code = min(Decimal("25.00"), allowed), "3"
                elif pr_mode == "coins":
                    pr, pr_code = q(allowed * Decimal("0.20")), "2"
                elif pr_mode == "deductible":
                    pr, pr_code = allowed, "1"
                else:
                    pr, pr_code = Decimal("0.00"), None
                paid = allowed - pr
            lines.append({
                "line_id": f"L{n:04d}-{idx}", "cpt": cpt, "mod": mod, "units": units,
                "billed": billed, "allowed": allowed, "paid": paid, "pr": pr, "pr_code": pr_code,
                "denied": denied, "deny_reason": reason if denied else None,
                "planted": reason if not denied else None,
                "shortfall": q(expected - allowed) if not denied and (payer, cpt) not in MISSING_RATES else Decimal("0"),
            })
        claims.append({"claim_id": f"SYN-{n:05d}", "payer": payer, "dos": dos,
                       "patient": f"PATIENT{n:04d}", "lines": lines})
    return claims


def write_csv(claims):
    with open(OUT / "payments.csv", "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["claim_id", "line_id", "payer", "service_date", "cpt_code", "modifier", "units",
                    "billed_amount", "allowed_amount", "paid_amount", "patient_responsibility",
                    "adjustment_codes"])
        for c in claims:
            for ln in c["lines"]:
                w.writerow([c["claim_id"], ln["line_id"], c["payer"], c["dos"].isoformat(), ln["cpt"],
                            ln["mod"], ln["units"], ln["billed"], ln["allowed"], ln["paid"], ln["pr"],
                            " ".join(_cas_codes(ln))])


def _cas_codes(ln):
    if ln["denied"]:
        return [f"CO-{ln['deny_reason']}"]
    codes = []
    if ln["billed"] - ln["allowed"] > 0:
        codes.append("CO-45")
    if ln["pr_code"]:
        codes.append(f"PR-{ln['pr_code']}")
    return codes


def _isa(control: int) -> str:
    seg = ("ISA*00*" + " " * 10 + "*00*" + " " * 10 + "*ZZ*" + "SYNPAYER".ljust(15) + "*ZZ*"
           + "SYNPRACTICE".ljust(15) + "*261209*1200*^*00501*" + f"{control:09d}" + "*0*T*:~")
    assert len(seg) == 106, len(seg)
    return seg


def write_835(claims):
    segs = [_isa(1), "GS*HP*SYNPAYER*SYNPRACTICE*20261209*1200*1*X*005010X221A1~"]
    st_count = 0
    for payer, cfg in PAYERS.items():
        pclaims = [c for c in claims if c["payer"] == payer]
        st_count += 1
        body = []
        total_paid = sum((ln["paid"] for c in pclaims for ln in c["lines"]), Decimal("0"))
        body.append(f"BPR*I*{total_paid:.2f}*C*ACH*CCP*01*999999999*DA*000000001*1999999999**01*999999998*DA*000000002*20260515~")
        body.append(f"TRN*1*SYNEFT{st_count:04d}*1999999999~")
        body.append("DTM*405*20260515~")
        body.append(f"N1*PR*{payer}~")
        body.append(f"REF*2U*{cfg['id']}~")
        body.append("N1*PE*Synthetic Family Practice*XX*1999999999~")
        body.append("LX*1~")
        for c in pclaims:
            charge = sum((ln["billed"] for ln in c["lines"]), Decimal("0"))
            paid = sum((ln["paid"] for ln in c["lines"]), Decimal("0"))
            pr = sum((ln["pr"] for ln in c["lines"]), Decimal("0"))
            status = "4" if paid == 0 and pr == 0 else "1"
            body.append(f"CLP*{c['claim_id']}*{status}*{charge:.2f}*{paid:.2f}*{pr:.2f}*12*PCN{c['claim_id'][4:]}*11*1~")
            body.append(f"NM1*QC*1*SYNTHETIC*{c['patient']}****MI*SYN{c['claim_id'][4:]}~")
            body.append(f"DTM*232*{c['dos']:%Y%m%d}~")
            for ln in c["lines"]:
                proc = f"HC:{ln['cpt']}" + (f":{ln['mod']}" if ln["mod"] else "")
                body.append(f"SVC*{proc}*{ln['billed']:.2f}*{ln['paid']:.2f}**{ln['units']}~")
                body.append(f"DTM*472*{c['dos']:%Y%m%d}~")
                if ln["denied"]:
                    body.append(f"CAS*CO*{ln['deny_reason']}*{ln['billed']:.2f}~")
                else:
                    co = ln["billed"] - ln["allowed"]
                    if co > 0:
                        body.append(f"CAS*CO*45*{co:.2f}~")
                    elif co < 0:
                        # paid above billed (overpayment): negative contractual adjustment
                        body.append(f"CAS*CO*45*{co:.2f}~")
                    if ln["pr_code"]:
                        body.append(f"CAS*PR*{ln['pr_code']}*{ln['pr']:.2f}~")
                body.append(f"REF*6R*{ln['line_id']}~")
                body.append(f"AMT*B6*{ln['allowed']:.2f}~")
        st = f"ST*835*{st_count:04d}~"
        se = f"SE*{len(body) + 2}*{st_count:04d}~"
        segs += [st] + body + [se]
    segs += [f"GE*{st_count}*1~", "IEA*1*000000001~"]
    (OUT / "payments.835").write_text("\n".join(segs) + "\n")


def write_answer_key(claims):
    by_payer: dict[str, Decimal] = {}
    lines = 0
    for c in claims:
        for ln in c["lines"]:
            if ln["planted"] and ln["planted"] != "overpayment" and ln["shortfall"] > TOLERANCE:
                by_payer[c["payer"]] = by_payer.get(c["payer"], Decimal("0")) + ln["shortfall"]
                lines += 1
    key = {
        "note": "Underpayments deliberately planted by generate_sample_data.py (shortfall > $0.50 tolerance).",
        "underpaid_lines": lines,
        "total_shortfall": f"{sum(by_payer.values(), Decimal('0')):.2f}",
        "by_payer": {p: f"{v:.2f}" for p, v in sorted(by_payer.items())},
        "denied_lines": sum(1 for c in claims for ln in c["lines"] if ln["denied"]),
    }
    (OUT / "answer_key.json").write_text(json.dumps(key, indent=2) + "\n")
    return key


def main():
    OUT.mkdir(exist_ok=True)
    rng = random.Random(SEED)
    claims = make_claims(rng)
    write_rates()
    write_csv(claims)
    write_835(claims)
    key = write_answer_key(claims)
    n_lines = sum(len(c["lines"]) for c in claims)
    print(f"Wrote {len(claims)} synthetic claims / {n_lines} lines to {OUT}")
    print(f"Planted underpayments: {key['underpaid_lines']} lines, ${key['total_shortfall']}")


if __name__ == "__main__":
    main()
