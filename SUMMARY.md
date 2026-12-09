# SUMMARY: what we learned, what to do next

*2026-12-09. Covers Parts 1–7. Details and sources are in `research/`. Nothing here is legal advice.*

## Bottom line

**Lead with Idea 1, Medicaid revalidation for small home care, ABA and behavioral health
agencies. Start in New York and South Carolina, with Missouri as a quick early test.** It has the strongest evidence,
the best timing, the most severe pain and a gap below the funded competitors. Keep Idea 2
(underpayment recovery) as a second product. Drop Idea 4 (MIPS).

## The 5 most important findings

**1. A federal crackdown created a nationwide revalidation wave for 2026–2028.**
On April 23, 2026, CMS wrote to every governor and state Medicaid director. Each state had to
send a two-year plan to revalidate "high-risk" providers early, more often than the 5-year
minimum. Providers with no NPI were named a priority. States are now doing it:
- **New York** just made ABA, home care agencies (LHCSAs) and waiver providers high-risk, which
  means a 3-year cycle, fingerprints for owners and site visits. Their notices start this winter.
- **South Carolina** put 5,713 providers, including ABA, personal care and behavioral health,
  on a 12-month rapid track. From June 2026, high-risk providers must revalidate **every year**.
- **Ohio** is revalidating every provider within 24 months.
- **Missouri** set a hard March 2, 2027 deadline for ABA and home health.

*Sources: `research/revalidation-by-state.md`, `research/validation.md`. I checked the CMS
letters, NY and SC myself in separate searches.*

**2. Agencies lose their Medicaid enrollment over paperwork, not fraud, and losing it is fatal
to the business.**
Minnesota went first in 2026:

| Of 5,583 high-risk providers | Count |
|---|---|
| Told they'd be dropped from Medicaid (disenrolled) | 3,411 (61%) |
| Dropped for incomplete or inaccurate applications | 2,491 (about 45% of all reviewed) |
| Referred for suspected fraud | 59 |

When an agency is dropped, its Medicaid billing stops that day. In New York, a moratorium on
new enrollment also blocks reinstatement, so a terminated ABA or home care agency can't simply
re-enroll. MACPAC, Congress's Medicaid advisory commission, says small, non-institutional
providers have the least admin capacity for this. Of the five ideas, this is the job where an
AI document-and-deadline service fits the cause of failure most directly.

**3. Funded competitors target other customers, and the cheap end is freelancers.**
Assured (raised a $19M Series A in July 2026) and Medallion do AI credentialing and payer
enrollment, and list Medicaid revalidation. Both sell to physician groups, health systems and
digital health, not home care or ABA agencies. Below them, Fiverr freelancers and enrollment
services charge **$75–$600 per application** or **$40–$500 per provider per month**. Agencies
also pay CMS's own application fee: $750 in 2026, $776 in 2027.
- **Pricing implication:** filling in forms is cheap. What agencies will pay for is not
  losing their enrollment. Sell **monitoring plus guaranteed on-time filing** per agency
  location. A starting hypothesis from `pricing.md`: **$149 per location per month + $350 per
  filing**. Test it in interviews.
- **Product constraints from New York:** only the agency's owner may e-sign, and offshore staff
  may not access state systems. The product must prepare and guide while the owner signs, and
  anyone using state portals must be in the US.

**4. Underpayment recovery has the most frequent complaints but the most crowded market.**
Billers and physicians complain steadily, made worse by insurers' 2025–26 automatic downcoding,
and paying 20–35% of what's recovered is an established model. But Rivet, MD Clarity,
Experian, AnnexMed and Medical Billing Wholesalers already sell this to small practices. The
Part 6 prototype found every planted underpayment from either a CSV or an 835 file within a
day's work, which shows the core check is easy to copy. Any edge would come from getting
contract rates in fast and handling the appeals.

**5. Two of the other ideas are weak, and one has a deadline but an incumbent.**
- **MIPS (Idea 4): drop it.**
  - The best possible bonus for 2026 was +1.05%.
  - Registries charge $199–$590 per clinician, and small practices can report through claims for free.
  - The number of clinicians in MIPS fell from 698,883 to 520,035 between 2021 and 2024.
  - CMS ends traditional MIPS after the 2030 performance year.
- **Medicaid-pending (Idea 3):** this has a dated reason to act. From January 1, 2027, Medicaid
  covers only up to 2 months before an application instead of 3, so slow applications cost
  nursing homes real money. But CoreCare (Y Combinator-backed) says "thousands of SNFs" use it,
  and recent quotes from nursing-home operators are scarce.
- **Clinical research invoicing (Idea 5):** the evidence is thin and dated (2016–2018 or vendor
  data). Validate it through interviews before doing anything.

## Ranking now

| Rank | Idea | Evidence | Pain | Competition | Timing | Verdict |
|---|---|---|---|---|---|---|
| 1 | Medicaid revalidation | High | Severe, but not constant | Medium; gap at small agencies | Strong (2026–28 wave) | **Lead with this** |
| 2 | Underpayment recovery | Medium-high | Most frequent, moderate | High | Neutral | Second product or lead magnet |
| 3 | Medicaid-pending (nursing homes) | Medium | High in dollars | Medium-high (CoreCare) | Strong (Jan 2027 cutoff) | Interview before deciding |
| 4 | Research site invoicing | Low-medium | Real but few public voices | Medium-high | Neutral | Validate by interviews only |
| 5 | MIPS reporting | High, but argues against | Low urgency | High | Weak (program ending) | **Drop** |

Part 2's evidence ranking was 1 > 3 > 2 > 5 > 4. Part 4's pain ranking put revalidation and
underpayment level, ahead of Medicaid-pending, research sites and MIPS. The two agree on the top
and bottom.

### Why Idea 1 suits two founders

- **Your friend's cold outreach fits it.** The targets are named: state lists say exactly which
  provider types are high-risk and when notices go out. Outreach timed to "your notice arrives
  this winter" should beat generic outreach (untested).
- **It is lighter on HIPAA than Ideas 2 and 3** (my inference; confirm with counsel).
  Revalidation files are mostly about the *provider*: ownership, licenses, NPI, locations. They
  don't contain patient data. Underpayment and Medicaid-pending work runs on protected health
  information (PHI) from day one, so they need the full `hipaa-checklist.md` setup first: about
  $3k–15k and 60–120 founder hours (labeled estimate).
- **Each state is its own build** (portals, forms, risk tiers), so depth in two or three states
  beats breadth.

### Main risks for Idea 1

1. **The wave may be temporary.** After 2028, revalidation comes every 1–5 years depending on
   state and risk tier. Fixes:
   - Go after states with short cycles (NY 3 years for high-risk, SC every year).
   - Grow into keeping agency enrollment records clean all year: ownership changes, new
     locations, licenses, exclusion checks.
2. **Some customers will be fraudsters.** Minnesota had 916 failed site visits. Vet customers,
   and never become the "help me get past the audit" vendor.
3. **Assured or Medallion could move down-market.** The defence is to be the specialist for
   small agencies first.

## Suggested next 2 weeks (after finals)

1. Interview 10–15 owners or office managers of ABA, home care (LHCSA) and behavioral health
   agencies in NY, SC and MO. Ask how they handled their last revalidation, who did it, and what
   it cost. Test the $149/month + $350/filing price.
2. Read NY's Provider Services Portal instructions and SC's notice letter end to end. Map every
   field and document.
3. Use the tracker (`prototypes/revalidation-tracker/index.html`) as a free lead magnet. Fix the
   NY and MO data gaps first.
4. Talk to one healthcare attorney: confirm the HIPAA status of revalidation work, and the rules
   for acting as an agency's authorized representative in each state portal.

## What's still unverified

**Medicaid revalidation**
- There is no national count of Medicaid-enrolled home care, ABA or behavioral health
  *agencies*, so customer numbers per state are judgment. A possible source is a count of
  provider-type codes in CMS's national NPI registry (NPPES).
- The CMS letter text itself wasn't read; it isn't on Medicaid.gov. Its content comes from
  Pennsylvania's bulletin and secondary summaries.
- **New York:** a garbled excerpt of the state health department's page lists ABA and home care
  agencies under "Exceptions to Revalidation". Read the page directly; it may only mean the
  enrollment freeze.
- **South Carolina:** the annual high-risk cycle comes from search excerpts of the official page.
  The state's July 2026 billing manual still says every 5 years.
- **Moratorium end dates:** Ohio's moratorium ended Nov 14 and New York's runs to about January
  2027. Whether either is extended is unknown.
- **Data gaps:** Texas's list of high-risk provider types and New Jersey's notice timing weren't
  found. Michigan and Maine data rest on search excerpts because their sites blocked automated
  access.
- **Not researched:** MA, AZ, TN, AL, LA, VA and CO; the search quota ran out.

**Other ideas**
- Whether Medallion or Assured actually serve home care or ABA agencies, and at what price.
- What nursing homes pay vendors for Medicaid-pending work: no public pricing found.
- Outsourced invoicing for research sites: no public pricing found.
- Typical underpayment rates at small practices from a non-vendor source.
- CoreCare's real product scope and pricing.
- How the January 2027 retroactive-coverage cutoff applies to long-term-care applications.

**Other checks**
- **HIPAA Privacy Rule change:** the effective date is Jan 18 or 19, 2027 depending on the
  source, and the proposed Security Rule update is still not final.
- **Pain quotes:** no Reddit quotes, because Reddit blocked every request. The revalidation
  quotes come mostly from news coverage of Minnesota. Capterra, G2, regulations.gov and some
  vendor and state sites also blocked or rate-limited access.

## What's in the repo

| Part | File | Status |
|---|---|---|
| 1 | `research/revalidation-by-state.md` + `revalidation-data.json` | 17 states (11 verified, 4 partial, 2 unverified); top 3: NY, OH, SC |
| 2 | `research/validation.md` | All 5 ideas; every claim labelled Verified or Unverified |
| 3 | `research/pricing.md` | Price ranges with sources, and starting-price hypotheses |
| 4 | `research/pain-quotes.md` | 88 verbatim quotes, each linked and dated |
| 5 | `research/hipaa-checklist.md` | Plain-English checklist and "before first PHI" list |
| 6 | `prototypes/underpayment-audit/` | Python tool reading 835 or CSV files; 33 tests; synthetic data only |
| 7 | `prototypes/revalidation-tracker/` | Offline single page built from Part 1 data; browser tests |

**Corrections I made to the agents' research files:**
- South Carolina's revalidation cycle: corrected from 5 years to every year for high-risk
  providers and 3 years for others.
- The HIPAA rule's effective-date discrepancy is flagged rather than resolved.
