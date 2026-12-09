# State Medicaid Provider Revalidation: State-by-State Map

**Date:** 2026-12-09
**Scope:** Home care / personal care, autism / ABA, and behavioral health providers in state Medicaid programs, with a focus on revalidation cycles, the 2026–2028 "off-cycle" waves, what each state requires, and what happens to a provider who misses the deadline.
**Companion data file:** `research/revalidation-data.json`. It uses the same facts in a machine-readable schema for the tracker prototype.

## Method note

- **Sources:** State Medicaid agency pages, fiscal-agent pages, provider bulletins and CFR text, collected with web search and page fetches. When a PDF would not render in the fetch tool, it was downloaded and converted with `pdftotext`. Facts marked "Verified (official source)" were read directly in that state's own document.
- **Confidence tags used throughout:**
  - **Verified (official source):** read directly in a .gov or official fiscal-agent document.
  - **Secondary source:** law firm, trade association, academic policy center (Georgetown CCF), news outlet, or an MCO relaying a state notice.
  - **Search-snippet only:** seen only in a search result excerpt because the page itself blocked automated access. Treat these as unverified until someone opens the page in a browser.
  - **Unverified/inferred:** my reasoning, not a sourced fact.
- **Sites that blocked access:**
  - eCFR (redirected to a bot check), so the CFR was read on Cornell LII.
  - DHCS California HTML pages (Incapsula). The DHCS June 2026 PDF did open.
  - michigan.gov (403).
  - maine.gov (403).
  - hca.wa.gov HTML (403). The WA FAQ PDF and GovDelivery bulletin did open.
  - tn.gov (403).
  - medicaid.alabama.gov (503).
  - enterprise.floridafx.gov (DNS not allowed in this session; it must be allowed in the session's network settings to fetch).
  - texmed.org (timed out).
- **Search budget:** The web-search budget ran out during the session. MA, AZ, TN, AL, LA and a few follow-ups were not researched. See "Gaps".
- **Federal default:** Where no state-specific rule was found, the cycle is listed as "federal default assumed" (5 years).

---

## 1. Federal baseline

| Rule | What it says | Source / confidence |
|---|---|---|
| **42 CFR 455.414** | "The State Medicaid agency must revalidate the enrollment of all providers regardless of provider type at least every 5 years." | https://www.law.cornell.edu/cfr/text/42/455.414 (Verified) |
| **42 CFR 455.450** | The state screens initial enrollments, re-enrollments and revalidations by risk level. **Limited:** license and database checks. **Moderate:** adds site visits. **High:** adds a criminal background check and fingerprints. A provider is bumped to **high** for a credible-allegation-of-fraud payment suspension, an existing Medicaid overpayment, an OIG or other-state exclusion in the last 10 years, or enrolling within 6 months after a moratorium on its type is lifted. | https://www.law.cornell.edu/cfr/text/42/455.450 (Verified) |
| **42 CFR 455.432** | Pre- and post-enrollment site visits are required for moderate- and high-risk providers. All enrolled providers must allow unannounced on-site inspections of any location. | https://www.law.cornell.edu/cfr/text/42/455.432 (Verified) |
| **42 CFR 455.434** | High-risk providers, and anyone with 5% or more direct or indirect ownership, must submit fingerprints within 30 days of request. | https://www.law.cornell.edu/cfr/text/42/455.434 (Verified) |
| **42 CFR 455.460** | States collect an application fee from institutional providers at enrollment and re-enrollment. Individual physicians and non-physician practitioners are exempt. The fee is waived if already paid to Medicare or another state. **2026 amount: $750** per application or practice location (MN DHS and Ohio ODM both state $750 for 2026; Verified). | https://www.law.cornell.edu/cfr/text/42/455.460 (Verified) |
| **42 CFR 438.602(b)** | The state must "screen and enroll, and periodically revalidate, all network providers of MCOs, PIHPs, and PAHPs". **Managed-care-only providers (common for ABA, behavioral health and HCBS) are therefore also subject to revalidation.** Plans may contract provisionally for up to 120 days pending enrollment. | https://www.law.cornell.edu/cfr/text/42/438.602 (Verified) |

### 2025–2026 federal actions (the big change)

1. **CMS letters on provider revalidation, April 23, 2026.**
   - **Who sent them:** CMS Administrator Dr. Mehmet Oz sent one letter to every governor and a separate State Medicaid Director letter.
   - **What states had to do:**
     - Governors had to confirm within 10 business days (about May 7) whether the state would do a "swift revalidation" of high-risk providers.
     - Medicaid Directors had to submit a two-year provider revalidation strategy within 30 days (about **June 5, 2026**).
   - **What the strategy had to cover:**
     - Off-cycle revalidation of providers in the "high" categorical risk level, more often than the 5-year minimum.
     - Priority for high-risk providers not screened in the past 12 months.
     - CMS expects every state's high-risk definition to include providers **without an NPI**. This pulls in personal care attendants and other non-medical HCBS providers, who often lack NPIs.
   - **Where the letter is posted:** Georgetown CCF reports that the SMD letter is not posted with the other SMDs on Medicaid.gov.
   - **Sources:**
     - Verified via PA DHS MA Bulletin 99-26-06, which recites the CMS request: https://www.pa.gov/content/dam/copapwp-pagov/en/dhs/documents/docs/publications/documents/forms-and-pubs-omap/mab2026082101.pdf
     - Secondary: https://ccf.georgetown.edu/2026/04/24/governors-and-state-medicaid-directors-get-a-new-assignment-from-dr-oz-quickly-recertify-high-risk-providers/ and https://natlawreview.com/article/cmss-push-medicaid-provider-revalidation-what-providers-need-know
   - **Effect:** Nearly every state now has a 2026–2028 off-cycle wave. Several states (NY, OH, WA) read the letter as "revalidate everyone within about 24 months". The NY DOH press release says CMS "requires all states to revalidate every Medicaid-enrolled provider within two years".
2. **Minnesota as the prototype.**
   - **What happened:** CMS took compliance action against MN in January 2026, and MN's Corrective Action Plan required off-cycle revalidation of about 5,600 providers in 13 high-risk services by May 31, 2026.
   - **Result:** 61% received disenrollment notices, and 45% of those required to revalidate (2,491) failed on incomplete or inaccurate paperwork. Details are in the MN section.
   - **Sources:** Secondary https://ccf.georgetown.edu/2026/07/08/revalidation-of-high-risk-medicaid-providers-early-lessons-from-minnesota/ ; Verified MN DHS one-pager https://mn.gov/dhs/assets/one-pager-mn-revalidate-2026_tcm1053-751966.pdf
3. **Federal moratoria.**
   - **Medicare home health agencies:** CMS imposed a 6-month nationwide Medicare moratorium on new HHA enrollment effective May 13, 2026 (CMS-6101-N). It was **extended and modified effective Nov 12, 2026** (CMS-6101-N2), and existing HHAs may again add branches.
   - **Medicaid home health:** CMS left any Medicaid HHA moratorium to the states. Only **Ohio and Rhode Island** adopted one.
   - **DMEPOS:** A separate nationwide DMEPOS medical-supply moratorium was published Feb 27, 2026.
   - **Sources:** Verified https://www.govinfo.gov/content/pkg/FR-2026-05-15/html/2026-09717.htm and https://public-inspection.federalregister.gov/2026-23241.pdf
4. **Deferrals and other federal pressure (Secondary, KFF).**
   - CMS deferred **$1.3B** of California claims on May 13, 2026, about $1.1B of it home care.
   - CMS sent program-integrity inquiries to CA, FL, ME and NY.
   - Minnesota deferrals totaled $350M.
   - Source: https://www.kff.org/medicaid/what-to-know-about-recent-federal-actions-involving-state-medicaid-program-integrity/
5. **Ordering/referring:** I found **no new 2025–2026 CMS ordering/referring rule** in my searches. Existing rules require ordering and referring NPIs on claims (Georgetown CCF). Not verified further.

---

## 2. Summary table

Cycle = the standing rule. "Wave" = the announced 2026–2028 off-cycle activity. Conf. = overall confidence.

| State | Cycle | 2026/2027 activity | Targeted types (our segments) | Site visit / fingerprints | Portal | Consequence of missing | Conf. |
|---|---|---|---|---|---|---|---|
| **NY** | Risk-tiered: high 3 yr, moderate 4 yr, limited 5 yr | 2-year plan (Jul 2026–Jun 2028). **Phase 2 (Winter 2026): ABA, 1915(c) HCBS waiver, LHCSAs newly designated high-risk.** 6-month moratorium on new ABA, LHCSA, DME, lab, pharmacy and MLTC enrollment (from Jul 27, 2026). | Home care (LHCSA), ABA, HCBS waiver | Moderate: site visit. High: site visit plus fingerprints for 5%+ owners. | Provider Services Portal (PSP); paper ended May 1, 2026 | Terminated at day 123 after first notice | Verified |
| **NJ** | 5 yr | 2-year strategy submitted early June 2026: high-risk not revalidated in 12 months first, then tiered for all | "High risk e.g. home health, nursing facility" | Federal risk-based (state detail not found) | NJMMIS / Gainwell revalidation packet (cover page required) | Claims pended and/or denied | Partial |
| **PA** | 5 yr per service location | **High-risk providers must revalidate by Dec 31, 2026** (MAB 99-26-06), then again Dec 2028, then back to 5 yr | High-risk = sanction or overpayment triggers, not service type. RCPA (secondary) says PT 59 attendant care is in the high-risk framework. | Not stated in the bulletin; federal risk-based | PROMISe | High-risk service location closed in PROMISe | Verified |
| **CA** | 5 yr (plus triggered off-cycle on ownership or location change) | Phase 1 (Jun–Dec 2026): DME, Drug Medi-Cal (SUD), labs, NEMT. **Phase 2 (Jan 2027–Jun 2028): home health, hospice, SNFs, non-NPI providers.** Possible HHA licensing moratorium. | Home health, SUD (Drug Medi-Cal). ABA and IHSS not named. | Fingerprinting and onsite reviews "as capacity comes online" | PAVE | Auto termination or deactivation (35-day response, 70-day submission windows) | Verified |
| **TX** | 5 yr; "certain providers more often based on risk" | Strategy submitted Jun 5, 2026. Off-cycle notices from HHSC/TMHP. Tightened extensions in 2026. | Not published (found) | High: fingerprints for 5%+ owners. Moderate: unannounced site visits. | PEMS (TMHP) | Disenrolled; must submit re-enrollment application. No blanket retro enrollment after Nov 30, 2025 (secondary). | Partial |
| **FL** | **Institutional, DME and out-of-state 3 yr; non-institutional 5 yr** | Statewide revalidation of all providers over 12–24 months (from Jun 2026). Moratoria on DME (ended Sep 19, 2026) and adult day care. ABA spending crackdown and ABA Task Force. | ABA (new = high), home health (revalidating = moderate), community BH (moderate) | **Fingerprints for all disclosed persons** (all risk levels); site visit for moderate/high at every renewal | Florida Medicaid / FX provider enrollment | Ineligible for FFS and managed-care payment after expiry | Verified |
| **IL** | 5 yr (cycle from original application date) | "Certain Medicaid providers" to revalidate in an upcoming two-year cycle (per April 2026 CMS guidance); list not published | Not published | Moderate and high: onsite visits. High: fingerprints. | IMPACT | Disenrolled; reactivation not retroactive | Verified |
| **MN** | 5 yr; **high-risk 3 yr** | Revalidate 2026 completed May 31, 2026 (5,583 providers, 61% disenrollment notices). Moratorium on new providers in 12 high-risk services extended Jul 15, 2026 (≥6 months). HSS program terminated Oct 31, 2025. | **CFSS/PCA agencies, EIDBI (autism), ARMHS, ACT, IRTS, peer recovery, ICS, IHS, adult day** | Unannounced site visit (moderate/high). Fingerprint background study for 5%+ owners (high). | MPSE portal (MN–ITS mailbox for letters) | 60-day termination notice with appeal rights | Verified |
| **OH** | 5 yr; shortened for "higher-risk" at the director's discretion (EO 2026-01D) | **All providers revalidate within 24 months** (bulletin Jul 21, 2026). Moratorium May 14–Nov 14, 2026 on HHAs, non-agency PCAs, home care attendants, PDN, hospice, waiver orgs and individuals. Extension unknown. | Home health, personal care aides, waiver providers (moratorium) | "In some instances" on-site visit; federal risk-based fingerprints | PNM module (Ohio Medicaid Provider Portal) | Terminated; reactivation dated when completed, no retro | Verified |
| **MI** | 5 yr "or more often if requested" | **Nothing found** (michigan.gov blocked) | Not found | Federal risk-based (search snippet) | CHAMPS | Enrollment closed; must ask PE to reopen | Unverified (search-snippet) |
| **SC** | **1 yr for high-risk; 3 yr for others** (rule effective 2026-06-01; coordinator cross-check) | **Rapid revalidation of 5,713 providers within 12 months (from Aug 2026)** out of about 76,000 | **ABA, personal care, rehab behavioral health**, HHAs, DME, LIPs | Yes, docs review plus site visits plus fingerprints for the rapid track | SCDHHS revalidation (letter with unique code) | Not stated in bulletin | Verified |
| **MO** | 5 yr | Off-cycle Phase I (deadline Oct 1, 2026: adult day, DME, autism-center clinics, no-NPI). **Phase II deadline Mar 2, 2027: home health, PDN, ABA, hospice, SUD.** | **ABA, home health, PDN, SUD, autism centers** | Not stated on MMAC pages | eMOMED (email notices) | Termination stops all payments; re-enroll; no extensions | Verified |
| **IN** | 5 yr | Accelerated 2-year revalidation (BT202694, Jun 4, 2026) of high-risk-at-enrollment providers, providers bumped to high, and **all waiver providers (PT 32)** | **HCBS waiver providers** | Waiver providers not previously screened at high are screened at **high** (fingerprints plus site visit) | IHCP Provider Healthcare Portal | Disenrolled; must complete a new enrollment | Verified |
| **WA** | 5 yr (HCA); DSHS at contract renewal | **All providers off-cycle by Jun 5, 2028**, unless they revalidated Jun 2025–Jun 2026 or are due Jun 2026–Jun 2028 | All | "Depending on risk level": unannounced site visits and background checks | ProviderOne | Terminated (30 days plus 90 days after deactivation notice) | Verified |
| **NC** | 5 yr (reverification) | Off-cycle reverification of high-risk NPI and atypical providers; notices late Sep 2026 | High-risk and atypical (no-NPI) providers | Bump-up to high triggers site visit (via PCG) and fingerprinting | NCTracks | Termination from all NCDHHS programs if screening is missed | Verified |
| **ME** | 5 yr | Cohorts 1–2 (personal care agencies, HHAs, hospice, assisted living, no-NPI): window opened Aug 17, 2026; **terminated Nov 17, 2026** if not filed; cohorts 3–5 ongoing | **Personal care agencies**, HHAs | Not found | MaineCare / MIHMS | Claims pended, then termination | Search-snippet only |
| **GA** | 5 yr | Past-due providers suspended from Jul 1, 2026 | All past-due | Not found | GAMMIS | Payment suspension, then termination 30 days after suspension letter; reinstatement not retroactive | Verified |

---

## 3. Per-state detail

### New York

- **Cycle (Verified).** Risk-tiered cycles:
  - High-risk: every 3 years.
  - Moderate-risk: every 4 years.
  - Limited-risk: every 5 years.
  - NY DOH revalidation page: https://healthweb-back.health.ny.gov/health_care/medicaid/integrity/provider_revalidation.htm
- **2026–2028 wave (Verified).** CMS approved NY's 2-year plan on Jul 27, 2026 (press release Aug 4, 2026). It covers more than 240,000 providers from Jul 2026 to Jun 2028.
  - **Phase 1 (notices from Jul 2026):** current high-risk providers, DME, and providers not revalidated since the COVID PHE.
  - **Phase 2 (beginning Winter 2026, i.e. now):** **newly designated high-risk providers, including ABA, HCBS under 1915(c) waivers, and Licensed Home Care Services Agencies (LHCSAs).**
  - **Phase 3 (early 2027):** atypical providers without an NPI. Every provider must get an NPI.
  - **Ongoing through Jun 2028:** remaining moderate and limited providers.
- **Moratoria (Verified, DOH page; dates from Manatt, secondary).**
  - **Scope:** A 6-month moratorium, CMS-approved Jul 27, 2026, on **new enrollments, reinstatements and CHOWs**.
  - **Affected classes:** labs, DMEPOS, **ABA**, **LHCSAs**, pharmacy, and MLTC plans (including PACE and MAP).
  - **Pending applications:** discontinued.
  - **What is not affected:** revalidation of already-enrolled providers continues.
  - **End date:** Six months from late July points to about late Jan 2027 (inferred), when an extension decision is due.
- **Requirements (Verified).**
  - **All providers:** identity, credentials, location and NPI checks.
  - **Moderate:** adds a pre- or post-enrollment site visit.
  - **High:** adds fingerprint background checks for **all owners with 5% or more**.
  - **Medicare overlap:** Medicare screening may satisfy site-visit or fingerprint requirements for dual-enrolled providers.
  - **PSP account needs (Manatt, secondary):** an NPI, a NY.gov Business Account, and a PIN to link the existing enrollment. Only the practitioner, owner or a disclosed authorized representative may e-sign. Offshore credentialing staff may not access state systems.
- **Notices and consequence (Verified).**
  - Notice arrives by USPS mail **and** email.
  - **123 calendar days** to complete from the initial notice. Reminder at day 60. Termination notice at day 90, effective day 123.
  - Filing before the termination date removes the termination.
  - Providers without an NPI cannot revalidate and will be terminated.
  - Do not start until the official notice arrives.
- **Open question (coordinator cross-check).** A search excerpt of the DOH revalidation page shows ABA, LHCSAs and pharmacy under an "Exceptions to Revalidation" heading. That seems to contradict their Phase 2 high-risk designation. The excerpt was garbled, so a person should read the page directly. One possible meaning is that new enrollment is frozen while revalidation continues.
- **Portal.** Provider Services Portal (PSP), https://www.emedny.org/PSP/. Paper revalidations ended **May 1, 2026** (search snippet of an eMedNY notice, revalidation_req_-_4-29-26.pdf).
- **Sources:**
  - https://healthweb-back.health.ny.gov/health_care/medicaid/integrity/provider_revalidation.htm (Verified)
  - https://healthweb-back.health.ny.gov/press/releases/2026/2026-08-04_revalidation_process.htm (Verified)
  - https://www.manatt.com/insights/newsletters/client-alert/new-york-medicaid-revalidation-provider-services-portal-and-temporary-enrollment-moratoriums (Secondary)
  - https://www.emedny.org/info/ProviderEnrollment/revalidation (search result only)
- **Not researched:** NY OMIG-specific enrollment audits.

### New Jersey

- **Cycle:** 5 years. The Gainwell revalidation letter cites the ACA. Verified: Gainwell letter hosted by a dental plan, https://www.dbp.com/content/dam/provider/dental/medicaid/NJ_Revalidation-instructions-Gainwell.pdf (undated).
- **Wave (Verified).** The NJ MAAC presentation (Jul 22, 2026) says NJ submitted a 2-year strategy in early June 2026:
  - Initial focus on high-risk categories not revalidated in the past 12 months.
  - Tiered prioritization of all provider types.
  - Technology and staffing upgrades with the Medicaid Fraud Division.
  - "High risk" is described as "certain provider types (e.g. home health, nursing facility)".
  - DMAHS had begun implementing while awaiting the CMS response.
  - Source: https://nj.gov/humanservices/dmahs/documents/boards/maac/MAAC_Meeting_Presentation_7-22-26.pdf
  - **No public list of targeted types or dates was found.**
- **Process (Verified).**
  - Send a Revalidation Cover Page plus the full enrollment package to the Gainwell Revalidation Unit by secure email, fax or mail. Requests are not processed without the cover page.
  - Credentials and signatures are required; e-signatures are now accepted.
  - Group practices must include all active members.
  - Specific entities must pay the application fee or attach proof of a fee paid to Medicare or a state Medicaid program in the past 5 years.
  - Source: https://www.njmmis.com/providerEnrollment.aspx
- **Consequence (Verified):** "claims submitted by that provider may be pended and/or denied."
- **Not found:** notice lead time, site visit and fingerprint specifics.

### Pennsylvania

- **Cycle (Verified):** every service location revalidates every 5 years. Submit **at least 60 days before** the revalidation date via PROMISe.
- **Wave (Verified, MA Bulletin 99-26-06, issued and effective Aug 21, 2026).**
  - **Who must revalidate by Dec 31, 2026:** all high-risk providers who last revalidated before Jul 1, 2025, plus selected high-risk providers who revalidated after that date.
  - **How PA defines high risk (criteria, not service types):**
    - CAF payment suspension (high for 10 years).
    - OIG or other-state exclusion in the last 10 years.
    - Overpayment over $1,500 that is more than 30 days old and neither repaid, under appeal, nor on a repayment plan.
    - Enrolling within 6 months after a moratorium is lifted.
    - Human Milk Banks and Diabetes Prevention Programs.
  - **Notices:** individual 90-day and 30-day notices by email.
  - **After this round:** next revalidation in December 2028, then back to a 5-year cycle.
- **Home care angle (Secondary, RCPA/PA Providers).** RCPA says DHS uses its 2016 screening framework and that **Provider Type 59 Attendant Care** is within the high-risk framework, while traditional personal assistance (specialty 362) does not appear to be. Not confirmed in the bulletin text.
  - https://www.paproviders.org/icymi-pa-medicaid-revalidation-initiative-and-implications-for-personal-assistance-hcbs-providers
  - https://www.paproviders.org/dhs-publishes-bulletin-on-off-cycle-revalidation-of-high-risk-providers
- **Consequence (Verified):** "high-risk provider service location closed in PROMISe."
- **Not found:** fee, site visit and fingerprint specifics. The federal rules apply.
- **Sources:**
  - Bulletin: https://www.pa.gov/content/dam/copapwp-pagov/en/dhs/documents/docs/publications/documents/forms-and-pubs-omap/mab2026082101.pdf
  - Enrollment documents: https://www.pa.gov/agencies/dhs/resources/for-providers/provider-enrollment-information/provider-enrollment-documents

### California

- **Cycle (Verified):** 5-year federal cycle plus state-triggered off-cycle revalidation. Changes in ownership, location or practice site must be reported within 35 days and trigger revalidation; this has been in place since August 2015.
- **Wave (Verified, DHCS letter to CMS, Jun 5, 2026).**
  - **Phase 1 (Jun–Dec 2026):** continued revalidation of DME, **Drug Medi-Cal (SUD treatment)**, clinical labs and NEMT, plus infrastructure build-out.
  - **Phase 2 (Jan 2027–Jun 2028):** off-cycle revalidation of:
    1. Elevated-risk types not screened in 12 months: DME, Drug Medi-Cal, labs, transportation, pharmacies, DPP.
    2. CDPH-screened moderate and high types: **Home Health Agencies**, certified hospices, SNFs.
    3. Providers without an NPI.
  - **Phase 3 (Feb 2028 onward):** steady state.
  - **Moratoria:** DHCS is seeking authority for moratoria on all provider types and a CDPH **home health agency licensing moratorium**; a hospice licensing moratorium has existed since 2022.
  - Source: https://www.dhcs.ca.gov/wp-content/uploads/2026/06/CA-Provider-Revalidation-Plan-for-CMS-6.5.2026.pdf
- **Process and consequence (Verified, same letter; 22 CCR 51000.55).**
  1. Written notice. The provider has **35 days** to elect to revalidate or withdraw. No response means automatic termination and deactivation.
  2. DHCS sends application instructions within 30 days (state regulation allows up to 180).
  3. The provider must submit a complete application within **70 days**, or it is automatically terminated.
  4. DHCS review takes up to 180 days; the provider has 60 days to cure deficiencies.
  5. Appeals go through W&I Code 14043.65.
  - Fingerprinting and onsite reviews are expedited "as capacity comes online". Medicare screening is reused where permissible.
- **Federal pressure (Secondary, KFF):** CMS deferred $1.3B (May 13, 2026), about $1.1B of it **home care**.
- **Segment notes (Unverified/inferred):**
  - IHSS home care workers are county-administered and generally not PAVE-enrolled agencies.
  - ABA is largely delivered via Medi-Cal managed care plans and DDS regional centers.
  - Both groups would be touched mainly through 42 CFR 438.602 network-provider enrollment.
- **Portal:** PAVE, https://pave.dhcs.ca.gov (named in the DHCS letter).
- **Blocked:** DHCS HTML pages were blocked (Incapsula). The June 8, 2026 stakeholder news was seen only as a search snippet.

### Texas

- **Cycle (Verified):** at least every 5 years. "Certain providers may be required to revalidate more often based on risk."
  - Submit electronically in **PEMS** at least **120 days** before the end of the enrollment period.
  - If the due date is within 180 days, "start revalidation now."
  - Missing the date means the provider "will be disenrolled from Medicaid and will not be eligible for payment" and must submit a re-enrollment application.
  - Texas submitted its CMS strategy on Jun 5, 2026. "Providers impacted by this off-cycle revalidation effort will be notified by HHSC or TMHP."
  - Source: https://hhs.texas.gov/node/2232
- **2026 enforcement (Secondary, MCO and BCBSTX relays of HHSC notices).**
  - From Feb 1, 2026, second and third extensions require an in-flight PEMS application filed before the due date.
  - From Jun 16, 2026, a 60-day extension applies only to in-flight applications.
  - HHSC ended blanket retroactive enrollment for applications after Nov 30, 2025.
  - HHSC asked MCOs to prioritize outreach to providers at highest risk of noncompliance (toolkit, Apr 2026).
  - Sources: https://www.bcbstx.com/provider/medicaid/education-and-reference/news/2026/02-06-2026-revalidation-application-required-receive-second-third-extension ; https://www.bcbstx.com/provider-medicaid/education-and-reference/news/2026/5-26-2026-action-required-complete-your-required-medicaid-revalidation
- **Screening (Search-snippet only, hhs.texas.gov/es/node/233696):** high-risk adds fingerprints for 5%+ owners; moderate-risk gets unannounced pre- and post-enrollment site visits. OIG screens after TMHP finds the application complete (https://oig.hhs.texas.gov/resources/providers/provider-enrollment, search result).
- **Unverified:** One search summary said TMHP would notify providers affected by the off-cycle change "beginning October 31, 2026" with completion "before June 5, 2028". I could **not** locate the page, so treat this as unverified.
- **Not found:** which Texas provider types (PAS/HCSS home care, ABA, LMHA) are treated as high risk.

### Florida

- **Cycle (Verified, Florida Medicaid Provider Enrollment Policy, February 2026, Rule 59G-1.060, effective Apr 8, 2026).**
  - **Institutional providers, DME, Medicare crossover-only, ORPs and out-of-state providers renew every 3 years.**
  - Non-institutional providers renew every 5 years.
  - Failure to renew makes the provider ineligible for payment under **both FFS and Medicaid managed care**.
  - Source: https://ahca.myflorida.com/content/download/28712/file/Provider%20Enrollment%20Policy.pdf
- **Risk levels (Verified, same policy). Unusually granular and directly relevant:**
  - **High:** *newly enrolling* behavior analysis practitioners (lead analysts and groups), newly enrolling mental health targeted case management, newly enrolling home health agencies, hospice, DMEPOS and SNFs, and CHOWs of those.
  - **Moderate:** community behavioral health services, newly enrolling case management agencies, labs, therapy groups, ambulance, and *revalidating* home health agencies, hospice, DMEPOS and SNFs.
  - **Limited:** HCBS providers, RBTs, BCaBAs, behavioral health technologists, and *revalidating* behavior analysts, MH-TCM and **personal care providers** with no fraud, abuse or overpayment allegations since last enrollment.
- **Requirements (Verified).**
  - **Fingerprints for all persons disclosed in the application**, through the Care Provider Background Screening Clearinghouse. This applies regardless of risk level and is stricter than federal; nonprofits can claim an exemption.
  - Site visits for **all moderate and high providers before enrollment and at every renewal**. The location must be fully operational, ADA-compliant and have signage readable from 20 ft. Home-based-only providers are exempt.
  - Surety bonds may be required for moderate and high providers.
  - Changes must be reported within 30 days.
- **Wave.**
  - **Statewide revalidation (Verified, Governor's press release Jun 12, 2026):** "statewide revalidation of all active Medicaid providers" plus SentiLink identity screening, and enrollment moratoria on DME suppliers and adult day care. https://www.flgov.com/eog/news/press/2026/governor-ron-desantis-announces-medicaid-integrity-initiative-crack-down-fraud
  - **Timing (Secondary, local news Jun 12, 2026):** "over the next 12 to 24 months"; non-responders will be disenrolled. https://www.mysuncoast.com/2026/06/12/florida-increase-scrutiny-medicaid-providers-over-next-two-years/?outputType=amp
  - **Results (Verified, Oct 6, 2026):**
    - More than 220 providers terminated.
    - More than 260 under payment restriction or suspension.
    - More than 400 site visits since January.
    - **ABA projected spend cut from $3.86B to $2.88B** and an ABA Task Force created.
    - Source: https://www.flgov.com/eog/news/press/2026/governor-ron-desantis-announces-results-floridas-medicaid-integrity-initiative
  - **DME moratorium:** ended Sep 19, 2026 (search snippet; Polsinelli/NLR).
- **Notice (Search-snippet only, FX knowledge base KA-01423):** about 90 days before agreement expiration. The page said it would be updated for the new enrollment system scheduled April 2026, so it may be stale. The site is not reachable from this session.

### Illinois

- **Cycle (Verified):** at least every 5 years. The cycle is generally driven from the original application date, and the due date is shown in IMPACT Basic Information.
- **Wave (Verified):** "In April 2026, CMS issued updated guidance… certain Medicaid providers will be required to complete revalidation within an upcoming two-year cycle." **No list of types or dates found.**
- **Notices (Verified):** email at **90 days and 30 days** before cycle end, sent per service location. Do not revalidate before the email arrives.
- **Consequence (Verified):** disenrolled, a break in enrollment, and "Reactivation… cannot be retroactive."
- **Screening (Verified, IMPACT High Risk Providers page):**
  - IMPACT uses CMS risk levels and sets its own levels for types CMS does not classify.
  - Moderate and high providers get onsite visits before and after enrollment.
  - High providers submit fingerprints and undergo criminal background checks.
  - DMEPOS must be accredited and have an onsite visit before approval or revalidation.
- **Sources:** https://hfs.illinois.gov/impact/providerrevalidation.html ; https://hfs.illinois.gov/impact/revalidationfaqs.html ; https://hfs.illinois.gov/impact/requirementsforhighriskproviders.html

### Minnesota

- **Cycle (Verified, MHCP Provider Manual, revised Feb 8, 2026).**
  - 5 years in general; **high-risk providers every 3 years**.
  - The first notice can arrive as early as 3.5 years (5-year cycle) or **1.5 years** (3-year cycle) after the last revalidation.
  - **30 days** to upload documents in MPSE or fax them. A request for more information carries another 30 days.
  - Then a **60-day notice of termination** with appeal rights.
  - Source: https://www.dhs.state.mn.us/dhs16_160862
- **Requirements (Verified).**
  - Moderate and high providers get an **unannounced site visit within 60 days**.
  - High-risk owners must complete a fingerprint-based background study within 30 days ($44 study fee plus fingerprint fee).
  - Institutional application fee: $750 per practice location (2026).
- **Minnesota Revalidate 2026 (Verified, DHS one-pager and Feb 5, 2026 deck).**
  - **The 13 high-risk services:**
    - Adult companion
    - Adult day
    - **Adult Rehabilitative Mental Health Services (ARMHS)**
    - **Assertive Community Treatment (ACT)**
    - **Community First Services and Supports (CFSS) / PCA agencies**
    - **EIDBI (autism)**
    - Individualized Home Supports
    - Integrated Community Supports
    - **Intensive Residential Treatment Services (IRTS)**
    - Night supervision
    - NEMT
    - **Recovery peer support**
    - Recuperative care
  - **Required documents:** ownership disclosures, locations and contacts, licenses, insurance, training, and evidence of enough qualified staff.
  - **Screening:** fingerprint background studies for 5%+ owners, then an OIG unannounced site visit.
  - **Results:**
    - 5,583 reviewed.
    - 2,061 revalidated.
    - **3,411 disenrollment notices**: 2,491 for incomplete or inaccurate administrative data, 916 for failed site visits, and 4 for failed background studies.
    - 59 referred to OIG.
  - **Appeals (secondary, via CCF):** about 2,600 appeals had been filed by Jun 24.
  - Sources: https://mn.gov/dhs/assets/one-pager-mn-revalidate-2026_tcm1053-751966.pdf ; https://content.govdelivery.com/attachments/MNDHS/2026/02/05/file_attachments/3545972/Minnesota%20Revalidate%202026_Providers-FINAL.pdf
  - **EIDBI:** high-risk since Jun 1, 2025. A temporary moratorium on new EIDBI providers took effect Nov 1, 2025 (search snippet).
- **Moratorium (Verified, Jul 15, 2026 release):** the pause on new providers in **12** high-risk services is extended "for at least another six months" (the original freeze began Jan 30, 2026). https://content.govdelivery.com/accounts/MNDHS/bulletins/42084d2
- **Housing Stabilization Services:** terminated; no HSS services reimbursed after Oct 31, 2025. Search result summarizing DHS pages: https://mn.gov/dhs/housing-stabilization-services-termination
- **What's next (Unverified/inferred).**
  - Survivors on a 3-year cycle are due again around spring 2029, so first notices could come about late 2027.
  - Providers that enroll when the moratorium lifts will be screened at high risk for 6 months, per 42 CFR 455.450(e).

### Ohio

- **Cycle (Verified):** 5 years, but Executive Order 2026-01D (May 18, 2026) and emergency rules let the Medicaid director shorten it for higher-risk providers. The EO detail is secondary (JD Supra/EBG).
- **Wave (Verified, ODM bulletin Jul 21, 2026):** "statewide revalidation process requiring **all providers** to complete revalidation within the next 24 months." Providers who revalidated Jun 1, 2025–Jun 1, 2026 are exempt. https://content.govdelivery.com/accounts/OHMEDICAID/bulletins/4216a06
- **Notices (Verified).**
  - The bulletin says at least 90 days ahead; the ODM FAQ says about 120 days.
  - Sent by mail and email to the PNM correspondence address and posted in the PNM correspondence folder.
  - Each provider number gets its own notice and must be revalidated separately.
- **Process and fee (Verified, ODM FAQ 2026).**
  - Review and update information, licenses and credentials; make ACA disclosures; e-sign a new provider agreement.
  - On-site visit "in some instances."
  - **Fee:** $750 (2026) for organizational providers only, paid by credit card. Waived with proof of payment to Medicare or another state in the past 2 years.
  - Source: https://dam.assets.ohio.gov/image/upload/medicaid.ohio.gov/Providers/Enrollment%20and%20Support/Provider_Revalidation_-_FAQ_2026.pdf
- **Consequence (Verified):** terminated. Reactivation is effective when completed: "gap in their ability to submit claims… ineligible for retroactive enrollment."
- **Moratorium (Verified).**
  - Effective **May 14 to Nov 14, 2026** "unless an extension is authorized by CMS".
  - **Covered PNM types:** 16 accredited HHA, **25 non-agency personal care aide**, **26 non-agency home care attendant**, 38 private duty nurse, 44 hospice, **45 waivered services organization**, **55 waivered services individual**, and 60 Medicare-certified HHA.
  - Existing providers can still revalidate.
  - Source: https://dam.assets.ohio.gov/image/upload/medicaid.ohio.gov/Home/Hospice_and_Home_Health_Moratorium_annoucement_2026.pdf
  - **Extension status after Nov 14 was not confirmed.** The CMS Nov 2026 Medicare HHA extension notes Ohio's Medicaid moratorium but says it is "not intended to impact" it.

### Michigan

- **Status:** **Partial / mostly search-snippet**, because michigan.gov returned 403 to every fetch.
- **Cycle (search snippets of MDHHS training decks):**
  - At least every 5 years "or more often if requested by MDHHS".
  - A letter goes to the CHAMPS correspondence address about 90 days before the revalidation period begins, with a second letter 30 days before the period ends.
  - Providers get a **90-day window** in CHAMPS.
  - Missing it closes the enrollment; the provider must contact MDHHS Provider Enrollment to reopen.
  - Sources: https://www.michigan.gov/documents/mdhhs/FAO_Revalidation_684218_7.pdf ; https://www.michigan.gov/documents/mdhhs/Group_Revalidation_688026_7.pdf (not opened, 403)
- **Home Help:** individual Home Help providers enroll and revalidate in CHAMPS (search result for the MDHHS Home Help CHAMPS instructions page).
- **2026 wave:** **None found.** I could not confirm whether Michigan published an off-cycle plan; it presumably submitted one to CMS (inferred).

### South Carolina (added)

- **Wave (Verified, Medicaid Bulletin MB# 26-027, Aug 12, 2026).**
  - About 76,000 providers are stratified into rapid or routine tracks.
  - **5,713 providers in rapid revalidation within 12 months**, including documentation review, **site visits and fingerprint-based criminal history checks**.
  - **Rapid-track types:**
    - DME
    - Home health agencies
    - **Rehabilitative behavioral health services providers**
    - Licensed independent practitioners (including groups)
    - **Applied behavior analysis providers**
    - **Providers offering personal care services**
  - Letters carry a unique revalidation code; revalidation cannot start without it.
  - Source: https://www.scdhhs.gov/sites/dhhs/files/(2026-08-12)%20Provider%20Reval%20Bulletin%20FINAL.pdf
- **Cycle (corrected by coordinator cross-check):** SCDHHS's revalidation page (https://www.scdhhs.gov/providers/revalidation) says that from **June 1, 2026**, providers that are high-risk under 42 CFR 455.450 or by state policy **revalidate annually**, and **all other providers every 3 years**. Home health, rehabilitative behavioral health and LIP behavioral health are named high-risk, and the Aug 2026 bulletin adds ABA and personal care to the rapid track.
  - **Conflicts:** Older 2024 bulletins say 3 years for high-risk. The Provider Administrative and Billing Manual dated 07-01-2026 still says 5 years for all non-DME providers. The revalidation page appears to be current.
  - **Confidence:** Partial (seen through search excerpts of the official page, not a full read). For the tracker, ABA, personal care/home care and behavioral health are set to 1 year and others to 3 years.

### Missouri (added)

- **Wave (Verified, MMAC notice May 4, 2026 and FAQ).**
  - **Phase I** (deadline Oct 1, 2026): adult day care, DME, providers without NPIs, other high-risk providers, and **clinics with the Autism Center specialty**.
  - **Phase II** (deadline **Mar 2, 2027**; notices Nov 1, 2026–Feb 1, 2027; termination actions from Mar 3, 2027): **home health, private duty nursing, ABA (type 73), hospice, substance use disorder (type 86)**.
  - **Notices:** 120, 90, 60 and 30 days by email to the eMOMED address.
  - **Extensions:** not granted.
  - **Applies to managed-care network providers:** yes.
  - **Fee:** $750 for some types.
  - **Consequence:** "Termination… stops all payments for claims"; reinstatement requires re-enrollment.
  - Sources: https://mmac.mo.gov/notice-of-off-cycle-revalidation-initiative/ ; https://dss.mo.gov/mhd/mmac-high-risk-provider-revalidation-faq

### Indiana (added)

- **Wave (Verified, BT202694, Jun 4, 2026).** Accelerated 2-year revalidation of:
  - Providers categorized high-risk at initial enrollment, screened at moderate.
  - Providers changed to high-risk, screened at high.
  - **All waiver providers (PT 32).** Those not previously screened at high are now screened at **high**, meaning fingerprints plus site visit.
- **Notices:** letter to the mail-to address, the IHCP Portal, and a public spreadsheet of due dates.
- **Consequence:** disenrolled; a **new enrollment** is required.
- **Source:** https://www.in.gov/medicaid/providers/files/bulletins/BT202694.pdf

### Washington (added)

- **Wave (Verified, HCA bulletin Aug 28, 2026 and FAQ Nov 2026).**
  - CMS directed HCA and DSHS to complete off-cycle revalidation of Apple Health providers by **Jun 5, 2028**.
  - **HCA-enrolled providers are exempt** if they revalidated Jun 2025–Jun 2026 or are due Jun 2026–Jun 2028. Everyone else must do it.
  - **DSHS-contracted providers** (social services, including many in-home care contracts; inferred) must revalidate if they did not recontract Jun 2025–Jun 2026 and are not due Jun 2026–Jun 2028.
  - **Timeline:** 30 days from the notice date, then a deactivation notice with **90 more days**. Payment continues during the process.
  - **Consequence:** terminated if not completed.
  - **Servicing-only providers** with no claims in 24 months are being deactivated.
  - **Screening:** site visits and background checks depend on risk level.
- **Sources:** https://content.govdelivery.com/accounts/WAHCA/bulletins/4262651 ; https://www.hca.wa.gov/assets/billers-and-providers/off-cycle-provider-revalidation-faq.pdf

### North Carolina (added)

- **Wave (Verified, NC Medicaid Jul 16, 2026):** off-cycle, expedited reverification of high-risk **NPI and atypical** providers not reverified in 12 months or due within 12 months. Notices with deadlines were expected by late September 2026 via the NCTracks inbox and email. https://medicaid.ncdhhs.gov/blog/2026/07/16/cycle-provider-reverification-taking-place-fall-certain-providers
- **Risk bump-up (Verified, Aug 11, 2026).**
  - Triggers: federal triggers plus NC-specific ones (an exempted disqualifying conviction; for Medicaid-only provider types, a CAF suspension in the last 12 months or a final overpayment above 20% of Medicaid receipts).
  - A bumped provider needs a site visit (via PCG) and fingerprinting, then **off-cycle revalidation 2 years after the bump-up**.
  - Missing the screening means **termination from all NCDHHS programs**.
  - Source: https://medicaid.ncdhhs.gov/blog/2026/08/11/provider-categorical-risk-level-adjustment

### Maine (added; search-snippet only, maine.gov returned 403)

- **Plan:** a five-cohort off-cycle plan submitted to CMS Jun 5, 2026.
- **Cohorts 1 & 2:** individual high-risk providers, providers without NPIs, **Personal Care Agencies**, **Home Health Agencies**, hospice, and assisted living services.
- **Timeline for cohorts 1 & 2:** window opened Aug 17, 2026; claims pended if not filed by Oct 16; **terminated effective Nov 17, 2026** if not filed by Nov 16.
- **Cohorts 3–5:** receive 60-day and 30-day notices.
- **Sources:** https://www.maine.gov/dhhs/oms/providers/provider-enrollment-revalidation/off-cycle-revalidation-plan ; https://www.maine.gov/dhhs/oms/providers/provider-bulletins/federally-required-mainecare-cycle-provider-revalidation-plan-october-2026-update-2026-10

### Georgia (added)

- **Status (Verified, DCH page dated Jun 1, 2026):** providers past due for revalidation are suspended from Jul 1, 2026. No payment for dates of service on or after that date, across FFS and the Georgia Families CMOs.
- **Reinstatement:** effective from the submission date (no retro).
- **Termination:** follows if not revalidated within 30 days of the suspension letter.
- **Portal:** GAMMIS, which publishes a public "Provider Revalidation Past Due by Provider Type" report.
- **Off-cycle plan:** not found.
- **Source:** https://dch.georgia.gov/node/35536

---

## 4. Ranked: 3 best states to launch in

**Criteria and weighting (my judgment):**
1. Density of small home care, ABA and behavioral health providers.
2. Revalidation frequency, which drives recurring need.
3. Process pain and complexity (site visits, fingerprints, new portals, short windows).
4. Active enforcement or waves happening **in the next 6–12 months**.
5. Accessibility for a 2-person startup: public rules, a single portal, and identifiable target lists.

**Caveat:** I did **not** find reliable counts of small agencies per segment per state. The "density" judgments below are inferred from program size and the state documents, not counted.

### 1. New York: the strongest fit on every criterion

- **Recurring need is written into rule.** NY has a 3-year cycle for high-risk providers, and **ABA, LHCSAs (home care) and 1915(c) HCBS waiver providers were just designated high-risk**. These are our three core segments, on the shortest cycle in the country, permanently (Verified).
- **Timing is now.** Phase 2 notices for exactly these types begin "Winter 2026". Each provider then has a 123-day window ending in termination (Verified).
- **Pain.**
  - Fingerprinting of all 5%+ owners plus site visits.
  - A brand-new portal (PSP) after paper was abolished, with NY.gov business account and PIN setup and owner-only e-signature.
  - A moratorium that blocks new ABA and LHCSA enrollment and reinstatement. **Losing enrollment could be existential, because a terminated agency cannot simply re-enroll while the moratorium lasts** (inference from the moratorium covering reinstatements).
- **Scale:** more than 240,000 enrolled providers. NY has a very large LHCSA and ABA sector (inferred; not counted here).
- **Risks.**
  - The DOH workflow is changing month to month; office hours and PSP instructions are still evolving.
  - It is a competitive, consultant-heavy market.
  - The owner-only e-signature rule and the ban on offshore access to state systems limit how much a third party can "do it for them". The product must be "prepare and guide", with the owner signing.

### 2. Ohio: universal wave plus a large HCBS long tail

- **Everyone revalidates within 24 months** (Jul 2026 to about mid-2028; Verified). That creates a predictable, statewide pipeline of ~90–120-day notices.
- The director can shorten cycles for "higher-risk" providers (EO 2026-01D). The emergency rules define "higher-risk" vaguely (secondary), which means uncertainty that providers will pay to manage.
- **Segment density.** Ohio's moratorium list shows a large base of **non-agency personal care aides, home care attendants, and waivered services organizations and individuals**. Many are tiny operators, likely under-resourced (inferred).
- **Process:** a single portal (PNM), clear public FAQ, a $750 organizational fee, and termination with **no retroactive reinstatement**, so a missed notice costs real revenue.
- **Risks.**
  - Ohio's revalidation is comparatively light (verify, update and e-sign), so each engagement may be lower value.
  - Many "waivered services individuals" are sole proprietors with low willingness to pay.
  - The moratorium status after Nov 14, 2026 is unknown.

### 3. South Carolina: precise segment match, defined target list, immediate deadline

- **SCDHHS explicitly put ABA providers, personal care providers and rehabilitative behavioral health providers into a 12-month rapid revalidation** (Aug 2026 to about Aug 2027), with site visits **and** fingerprinting for all 5,713 rapid-track providers (Verified).
- That is a bounded, named market of high-pain events, accessible for a 2-person team and good for learning and case studies.
- **Risks.**
  - A small state. *(Coordinator correction: the ongoing cycle is now known. From 2026-06-01 SCDHHS requires high-risk providers to revalidate **annually** and others every 3 years. That makes SC a recurring market, not a one-off wave, and strengthens its #3 ranking. See the SC section.)*
  - The consequence of missing is not stated in the bulletin.
  - Many of the 5,713 are LIPs and DME, not our segments.

### Honorable mentions

- **Minnesota.**
  - **Strengths:** the best evidence of pain. 45% of required providers failed on paperwork, and the targeted services map directly to home care (CFSS/PCA), autism (EIDBI) and behavioral health (ARMHS, ACT, IRTS). There is a statutory 3-year high-risk cycle.
  - **Why not top 3:** the big wave **is already over** (May 2026). Survivors are not due again until about 2029. New enrollment is frozen in 12 services. The near-term opportunity is appeals or re-enrollment support and the post-moratorium enrollment wave, which are high-risk screenings.
  - **Assessment:** a strong #4 and a great source of case studies and pain quotes.
- **Missouri:** a tactical, immediate opportunity. ABA, home health, PDN and SUD providers face a **hard Mar 2, 2027 deadline with no extensions**, and notices run now through Feb 2027. Small market.
- **Florida:** 3-year cycle for institutional providers, fingerprints for everyone, site visits at every renewal for moderate and high risk, and an aggressive ABA crackdown. It is a high-pain market, but the timing of FL's statewide wave and its notice mechanics could not be verified (FX site unreachable).
- **Pennsylvania:** large home care market, but the Dec 31, 2026 high-risk deadline is 3 weeks away, high risk is defined by sanctions rather than service type, and the next round is December 2028. Low near-term fit.

---

## 5. Gaps / unverified

1. **CMS SMD letter text (Apr 22–23, 2026)** was not read directly; it is not posted on Medicaid.gov per Georgetown CCF. The contents were confirmed via the PA DHS bulletin and secondary summaries. The Medicaid Provider Enrollment Compendium (MPEC, Nov 2025, https://www.medicaid.gov/medicaid/program-integrity/downloads/mpec.pdf) was cited by CA and PA but not opened.
2. **Texas:** the high-risk provider-type list, the off-cycle notice start date (the "Oct 31, 2026 / Jun 5, 2028" claim is unverified), and the application fee procedure.
3. **Michigan:** all facts are from search snippets (michigan.gov 403). There is no evidence of a 2026 off-cycle plan, and none of its absence.
4. **New Jersey:** notice lead time, targeted types and timing of the off-cycle wave, and site visit and fingerprint practice.
5. **Illinois:** which providers fall in the "upcoming two-year cycle".
6. **California:** how IHSS and ABA (managed care, regional centers) providers will be swept in; DHCS web pages were blocked.
7. **Florida:** statewide revalidation notice mechanics in the new FX enrollment system (enterprise.floridafx.gov not reachable from this session; it must be allowed in network settings).
8. **Ohio:** whether the Medicaid moratorium on home health, PCAs and waiver providers was extended past Nov 14, 2026.
9. **New York:** whether the 6-month moratorium (from about Jul 27, 2026) is extended past about Jan 2027. OMIG enrollment activity was not researched.
10. **Maine:** facts are search-snippet only (maine.gov 403).
11. **Not researched (web search budget exhausted):** MA, AZ, TN (TennCare reportedly must revalidate high-risk and no-NPI providers by Jun 30, 2027 per a search summary; unverified), AL, LA, VA, CO, MD.
12. **Provider counts by segment and state** (LHCSAs, ABA agencies, BH agencies) were not gathered. The ranking's "density" criterion is inferred.
13. **No new CMS ordering/referring rule** for 2025–2026 was found; this may be a search gap rather than an absence.


---
**Coordinator cross-checks (2026-12-09, separate searches):**
- **NY:** Law-firm summaries (Ropes & Gray, Manatt, Holland & Knight) confirm a CMS-approved 3/4/5-year risk-tier cycle, ABA and LHCSAs in Phase 2, fingerprints for owners with 5% or more, and a 6-month enrollment moratorium from about late July 2026 to late January 2027. Sources: https://www.ropesgray.com/en/insights/alerts/2026/07/new-york-state-department-of-health-imposes-six-month-medicaid-provider-enrollment-moratorium , https://www.manatt.com/insights/newsletters/client-alert/new-york-medicaid-revalidation-provider-services-portal-and-temporary-enrollment-moratoriums
- **SC:** The 5,713-provider rapid track is confirmed. The **cycle was corrected** from 5 years to 1 year for high-risk and 3 years for others; see the SC section.
- **MN:** Confirmed 5,583 reviewed, 2,061 revalidated, 3,411 notified of disenrollment (see validation.md).
