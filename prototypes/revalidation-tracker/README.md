# Medicaid revalidation tracker (prototype)

A single HTML page where a provider picks their **state**, **provider type** and **last
enrollment/revalidation date**. It shows:

- estimated next revalidation deadline and days left
- when to expect the state's notice, and a suggested prep start date (6 months out)
- screening risk level, site visit and fingerprint requirements, application fee, portal
- documents usually required, the consequence of missing it, and a highlighted warning when the state is running a 2026–2027 off-cycle wave (which can set an earlier deadline than the estimate)
- the sources behind each state's data
- a calendar file (.ics) with reminders for prep start, expected notice and deadline

**Open `index.html` in any browser.** It needs no server and no internet. Nothing typed
into it leaves the browser.

> **Estimate only. Not legal advice.** The real deadline is the one in the state's notice or
> provider portal. The page says this at the top and next to every result.

## How the estimate works

```
cycle    = provider-type cycle for that state  → else state default → else federal 5-year maximum
deadline = last enrollment/revalidation date + cycle   (Feb 29 → Feb 28)
notice   = deadline − state's published notice lead time (if any)
```

The federal floor is 42 CFR 455.414: states must revalidate every provider at least every
5 years. Many states pick shorter cycles for some types, and many assign the actual due date
by letter, so the estimate can be early or late.

## Data

All state rules come from `research/revalidation-data.json`, the machine-readable
output of Part 1 (`research/revalidation-by-state.md`). `build.py` embeds the JSON into
`template.html` to produce `index.html`, so the page and the research always match:

```bash
python3 build.py
```

`build.py` also checks the data (every state has a name, cycle lengths are 0–10 years).

The example buttons on the page are **synthetic**: invented agencies and dates, not real
providers.

## Tests

```bash
node tests/browser-test.js
```

Uses the pre-installed Playwright/Chromium. It builds a page from
`tests/fixture-data.json` (invented test values) and checks the cycle fallbacks, the
leap-day rule, the notice date, the overdue and future-date warnings, and that the data
is HTML-escaped (no script injection from the JSON). It then renders every state and
provider type in the real `index.html` and fails on any JavaScript error.

## Limits

- Only as current as the research date shown on the page. State rules change.
- Four broad provider types. States define dozens, with different risk levels.
- Doesn't model state-assigned due dates, moratoria, or "revalidate with every license
  renewal" rules beyond the notes text.
