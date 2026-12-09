# Underpayment audit prototype

Flags claims an insurer paid **below the contracted rate**, with the dollar shortfall
per line, per claim and per payer. Input is either an **X12 835 remittance** or a
**simplified CSV**, plus a **contract rate sheet CSV**. Output is three CSVs and one
HTML report.

> **All data in this folder is synthetic.** The practice, payers, patients, NPIs,
> rates and claims are invented by `generate_sample_data.py`. Do not put real
> patient data (PHI) into this prototype or this repository. See
> `../../research/hipaa-checklist.md` before touching real remittances.

Plain Python 3.10+. No third-party packages needed to run it; `pytest` is needed only for the tests.

## Quick start

```bash
cd prototypes/underpayment-audit
```

```bash
python3 -m underpayment_audit --payments sample_data/payments.835 --rates sample_data/contract_rates.csv --out output --contingency-pct 25
```

Then open `output/report.html` in a browser. A pre-generated copy is in
`sample_output/` if you just want to look.

The same data as CSV gives identical results:

```bash
python3 -m underpayment_audit --payments sample_data/payments.csv --rates sample_data/contract_rates.csv --out output
```

Regenerate the synthetic data (deterministic, seed 42):

```bash
python3 generate_sample_data.py
```

Run the tests:

```bash
python3 -m pytest -q
```

## Inputs

### Contract rate sheet (`--rates`, CSV)

| column | required | notes |
|---|---|---|
| `payer` | yes | matched to the remittance payer name, case/space-insensitive |
| `cpt_code` | yes | CPT/HCPCS code |
| `contracted_rate` | yes | allowed amount per unit |
| `modifier` | no | a row with a modifier wins over the code's no-modifier row |
| `effective_start`, `effective_end` | no | `YYYY-MM-DD`, inclusive; matched to date of service |

### Payments, simplified CSV (`--payments`)

One row per service line. Required: `claim_id, payer, cpt_code, paid_amount`.
Optional: `line_id, service_date, modifier, units, billed_amount, allowed_amount,
patient_responsibility, adjustment_codes` (e.g. `CO-45 PR-2`). `$` and `,` in amounts are fine.

### Payments, X12 835 (`--payments`)

Detected automatically when the file starts with `ISA`. Delimiters are read from the
ISA segment. Segments used: `N1*PR` (payer), `CLP` (claim), `DTM*232`/`DTM*472`
(dates), `SVC` (code, modifiers, charge, paid, units), `CAS` (adjustments; `PR`
group = patient responsibility), `AMT*B6` (allowed), `REF*6R` (line control number).
Several `ST`/`SE` transactions in one file (e.g. one per payer) are supported.

## How a line is judged

```
expected allowed = contracted_rate × units, capped at billed charge ("lesser of")
actual allowed   = AMT*B6 / allowed_amount if reported, else paid + patient responsibility
shortfall        = expected − actual
```

| status | meaning |
|---|---|
| `UNDERPAID` | shortfall greater than the tolerance (default $0.50; `--tolerance`, `--tolerance-pct`) |
| `OK` | within tolerance |
| `OVERPAID` | paid above contract (reported; a compliance risk, not revenue) |
| `DENIED` | $0 paid and $0 patient responsibility: a denial, which is a separate appeal workflow; never counted as underpayment |
| `NO_CONTRACT_RATE` | no rate on file for that payer + code + date: fix the rate sheet |

Options: `--no-lesser-of-billed` turns off the billed-charge cap;
`--contingency-pct 25` adds the fee a contingency recovery service would earn if every
dollar were recovered.

## Outputs (`--out`)

- `line_findings.csv`: every line, with status, expected vs. actual, shortfall, CAS codes
- `claim_summary.csv`: per claim, sorted by shortfall
- `payer_summary.csv`: per payer: % of lines underpaid, total shortfall, top 3 codes by shortfall
- `report.html`: self-contained page with summary cards, payer table and top 25 claims

## What the synthetic data contains

`generate_sample_data.py` builds 160 claims (299 lines) for a fictional practice and
three fictional payers, and plants:

- **Acme Health Plan** still paying its 2025 fee schedule on some 2026 dates of service
- **Bluebird Mutual** wrongly cutting E/M visits with modifier 25 by 50%
- random one-off 5–20% underpayments
- **Cedar Valley Health** denials (must *not* be reported as underpayments)
- a code missing from Bluebird's rate sheet (`NO_CONTRACT_RATE`)

`sample_data/answer_key.json` records what was planted. The tests check that the tool
finds exactly that, from both the CSV and the 835: 46 lines, $1,078.00.

## Known limitations (it's a prototype)

- Rates are flat per code. Real contracts also use % of Medicare, multiple-procedure
  and bilateral reductions, site-of-service differentials, carve-outs, case rates,
  sequestration on Medicare Advantage, and so on. Each needs a rule.
- Shortfall is measured on the **allowed** amount. When the patient owes coinsurance,
  part of a corrected payment shifts to the patient, so the payer's share of the
  recovery is smaller than the shortfall.
- Claim-level CAS adjustments and `PLB` provider-level adjustments (offsets,
  recoupments) are ignored.
- Payers are matched by name; real data should use payer IDs (`REF*2U` / `N1*PR*..*XV`).
- No 837 (claim) matching, so re-submitted or split claims aren't linked.
- Not validated against real payer 835s. Before using real files, read the
  HIPAA checklist and sign BAAs.
