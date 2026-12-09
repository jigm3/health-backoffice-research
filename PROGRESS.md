# PROGRESS — AI-native healthcare back-office research

Running log. Updated after every part so work can resume if interrupted.

## Status

| Part | Output | Status |
|---|---|---|
| 1. State revalidation map | research/revalidation-by-state.md (+ revalidation-data.json for Part 7) | done: 17 states (11 verified, 4 partial, 2 unverified) |
| 2. Validate weak evidence | research/validation.md | done |
| 3. Pricing | research/pricing.md | done |
| 4. Pain quotes | research/pain-quotes.md | done (Reddit fully blocked) |
| 5. HIPAA checklist | research/hipaa-checklist.md | done |
| 6. Underpayment audit prototype | prototypes/underpayment-audit/ | done: 33 tests pass; finds all 46 planted underpayments ($1,078.00) in both 835 and CSV |
| 7. Revalidation tracker prototype | prototypes/revalidation-tracker/ | done: index.html built from Part 1 JSON; browser tests pass (17 states x 4 types) |
| Summary | SUMMARY.md | done |

## Assumptions / judgment calls

- Project root = the repo `jigm3/health-backoffice-research` (cloned at `/home/user/health-backoffice-research`; `/home/user/ai-backoffice-startup` is a symlink to it).
- Git: work is committed and pushed after each part to branch `claude/backoffice-research` (not `main`), so `main` stays untouched until you merge.
- "Today" is 2026-12-09, so "2027 waves" means announcements visible as of Dec 2026.
- Parts 1–5 are researched in parallel by separate research agents; Parts 6–7 are built directly.
- Part 1 also emits a machine-readable `research/revalidation-data.json` so the Part 7 tracker uses exactly the same data.
- Prototype data is 100% synthetic (fake NPIs, fake patients, fake payers). No real PHI anywhere.

## Log

- 2026-12-09: Created folder structure and this log. Launched research for Parts 1–5.
- 2026-12-09: Cloned jigm3/health-backoffice-research; project now lives in the repo. Pushing after each part.
- 2026-12-09: Part 6 done. Stdlib-only Python package; 835 + CSV parsers, effective-dated rate sheet, lesser-of-billed rule, denials kept separate from underpayments. Synthetic data generator with an answer key. Limitations listed in its README (flat rates only, no PLB/claim-level CAS, payer matched by name).
- 2026-12-09: Part 3 done. Two key facts cross-checked: $776 CY2027 enrollment fee; traditional MIPS ends after the CY2030 performance year. Blocked sites: Capterra, Software Advice, GetApp, two vendor sites. Little public pricing exists for Medicaid-pending (nursing home side) or site invoicing.
- 2026-12-09: Part 5 done. The Security Rule update is still only proposed (target 07/2027). The Privacy Rule final rule (published 2026-11-19) is cross-checked; sources give its effective date as 2027-01-18 or 01-19, so the 1-day discrepancy is flagged. hhs.gov blocked automated fetches, so some HHS text comes from search snippets.
- 2026-12-09: Part 2 done. Evidence ranking: 1 > 3 > 2 > 5 > 4. Cross-checked the CMS 2026-04-23 off-cycle revalidation letters and Minnesota's 61% disenrollment outcome. The web-search quota ran out near the end, so a few vendor checks are listed as open.
- 2026-12-09: Part 4 done. 88 verbatim quotes, each checked as an exact string against the downloaded page text. Reddit returned 403 on every request and search excluded the domain, so there are no Reddit quotes. regulations.gov was rate-limited, G2 and allnurses were blocked. Loudness ranking: revalidation ≈ underpayment > Medicaid-pending > research sites > MIPS. Caveat: revalidation pain is mostly news coverage of Minnesota.
- 2026-12-09: Part 1 done. Covers the 10 priority states plus SC, MO, IN, WA, NC, ME and GA. Top 3 to launch: NY, OH, SC. Cross-checks: NY confirmed. The SC cycle was **corrected** from 5 years to 1 year for high-risk and 3 years for others (SCDHHS rule effective 2026-06-01). Not researched because the search quota ran out: MA, AZ, TN, AL, LA, VA, CO.
- 2026-12-09: Part 7 done. A single offline HTML page built from research/revalidation-data.json by build.py. It has a disclaimer at the top and next to each result, synthetic example buttons, a .ics reminder download, and an off-cycle wave warning (a wave can make the deadline earlier than the cycle estimate). Playwright tests cover the date maths, the fallbacks and HTML escaping.
- 2026-12-09: SUMMARY.md written. Recommendation: lead with Medicaid revalidation (NY, SC, MO quick early test); underpayment recovery as a second product; drop MIPS.

## What's next (if resuming)
1. Fill the Part 1 gaps: MA, AZ, TN, AL, LA, VA, CO; TX high-risk types; NJ notice timing; the NY "exceptions" wording; confirm the SC annual cycle on the full page.
2. Count target agencies per state (NPPES taxonomy counts or state rosters) to replace judgment-based density.
3. Check whether Medallion and Assured serve home care or ABA agencies, and their pricing.
4. Customer interviews (NY/SC/MO agency owners) to test the pricing hypothesis.
5. Underpayment prototype: payer IDs, PLB/claim-level CAS, %-of-Medicare contract terms.
