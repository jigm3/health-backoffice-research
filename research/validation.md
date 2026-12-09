# Validation research: 5 AI-native healthcare back-office ideas

**Date:** 2026-12-09
**Prepared for:** 2-person student founding team
**Question:** For each idea, what is the strongest evidence for and against on (a) how many customers there are, (b) how the work is done today, and (c) which competitors exist?

## Method and labels

- I used web searches and fetched pages, and pulled text out of PDFs with `pdftotext` when the fetch tool could not read them. Primary sources (CMS, OIG, KFF, MACPAC, MedPAC, state auditors, trade associations) come first. Vendor sites are used only to show that a competitor exists and what it claims, and are marked "vendor claim".
- Labels used on every claim:
  - **Verified**: I opened the page or PDF and read the statement myself. The URL is cited.
  - **Verified (search result)**: the statement appeared in the search-result text for that URL, but I did not open the full page. This is weaker than Verified.
  - **Unverified**: from memory, an inference, or a weak source. Treat as a hypothesis.
- Blocked or broken pages: Becker's Hospital Review (403), the LeadingAge NY partner page (403), BusinessWire (403), the CenterWatch article (404) and the ExaCare article (404). Raw PDF fetches from AMA, MACPAC, SCRS and CMS needed local text extraction, which worked.
- **Limit hit:** the shared web-search budget for this session ran out near the end of the research. A few items I meant to check (CoreCare's own product page, Florence's site-finance features, Healthmonix's product name, TruBridge) stayed unchecked and are listed under "Still unverified".
- None of the market-size numbers below is a TAM in dollars. They are counts of potential customers, plus "spend signals" (evidence that someone already pays for this).

---

## Idea 1: Medicaid revalidation for small providers (home care, ABA/autism, behavioral health)

### Market size (number of potential customers)

| Metric | Value | Label / source |
|---|---|---|
| Federal rule: states must revalidate **every** Medicaid provider at least every 5 years | 42 CFR 455.414 | **Verified (search result)**: https://www.ecfr.gov/current/title-42/chapter-IV/subchapter-C/part-455/subpart-E ; also stated in MACPAC June 2026 Ch. 7 (**Verified**, read): https://www.macpac.gov/wp-content/uploads/2026/06/Chapter-7-Provider-Enrollment-and-Credentialing-in-Medicaid.pdf |
| Medicare-certified home health agencies (2024) | 12,234 (up from 12,057 in 2023) | **Verified (search result)**: MedPAC July 2026 Data Book, https://www.medpac.gov/wp-content/uploads/2026/07/July2026_MedPAC_DataBook_Sec8_SEC.pdf |
| BCBA certificants (individuals, not agencies), Apr 1 2026 | 83,586 BCBAs; 253,397 RBTs | **Verified (search result)**: https://www.bacb.com/bacb-certificant-data |
| Medicaid enrollees using HCBS/home care | ~5.1M people | **Verified (search result)**: KFF, https://www.kff.org/medicaid/state-indicator/medicaid-enrollees-using-home-care-services/ (the year label could not be confirmed) |
| Minnesota alone: high-risk providers in 13 service types required to revalidate off-cycle in 2026 | 5,583 | **Verified**: Georgetown CCF, https://ccf.georgetown.edu/2026/07/08/revalidation-of-high-risk-medicaid-providers-early-lessons-from-minnesota/ |
| Massachusetts: high-risk FFS providers planned for off-cycle revalidation | ~800 | **Verified (search result)**: https://www.mass.gov/doc/response-letter-to-cms-on-provider-revalidation/download |
| National count of Medicaid-enrolled personal-care/HCBS, ABA, or behavioral-health *agencies* | **Not found** | No authoritative national count. CauseIQ lists 33,893 "mental health organizations" (**Unverified**, commercial directory: https://causeiq.com/directory/mental-health-organizations-list/) |

**Read-across (Unverified, my inference):** Minnesota is about 1.7% of the US population and had 5,583 high-risk providers in only 13 service types. If that ratio held nationally, there would be tens of thousands of agencies in high-risk categories facing accelerated revalidation. State risk designations differ widely, so this is an order of magnitude only.

### Why now: the 2026 regulatory shock (strongest evidence in this whole report)

- **Verified:** On April 23, 2026, CMS Administrator Oz sent letters to all governors and state Medicaid directors. States had 10 business days to commit to swift revalidation of high-risk providers and 30 days to submit a **two-year provider revalidation strategy**. Providers without an NPI are to be treated as high-risk, and providers not screened in the past 12 months are a priority. CMS said it would weigh a state's failure to commit when evaluating fraud and abuse in that state. Sources: https://www.nixonpeabody.com/insights/alerts/2026/04/28/cms-announces-nationwide-medicaid-provider-revalidation-initiative ; https://ccf.georgetown.edu/2026/04/24/governors-and-state-medicaid-directors-get-a-new-assignment-from-dr-oz-quickly-recertify-high-risk-providers/ (search result)
- **Verified:** Minnesota's outcome, as of June 9, 2026:
  - 2,061 (37%) of 5,583 providers revalidated.
  - 3,411 received disenrollment notices.
  - **2,491 (45% of all those required) were disenrolled for "incomplete or inaccurate applications."** 916 failed the unannounced site visit, and only 59 were referred to the state OIG.
  - 2,600 providers appealed. The author says some were terminated because the state could not review their applications before the deadline.
  - Source: https://ccf.georgetown.edu/2026/07/08/revalidation-of-high-risk-medicaid-providers-early-lessons-from-minnesota/
- **Verified (search result):** Minnesota paused new EIDBI (autism) provider enrollments until April 30, 2027. https://mn.gov/dhs/mnrevalidate
- **Verified (search result):** Iowa's revalidation initiative runs in two phases, July 1, 2026 to June 30, 2028. California, North Dakota and Vermont posted their strategies (CCF, above). Wyoming has a provider revalidation initiative page: https://health.wyo.gov/healthcarefin/medicaid/provider-revalidation-initiative/
- **Verified:** In Pennsylvania, Provider Type 59 Attendant Care (personal assistance HCBS) is in the high-risk framework and "should anticipate additional revalidation activity or off-cycle review." https://www.paproviders.org/icymi-pa-medicaid-revalidation-initiative-and-implications-for-personal-assistance-hcbs-providers
- **Verified:** CMS released a 173-page ABA Toolkit for states on Aug 4, 2026. It covers five-year revalidation and ownership disclosure, and flags high-volume or telehealth-heavy ABA billing. New York imposed a 6-month moratorium on new ABA enrollments and changes of ownership. https://natlawreview.com/article/client-alert-centers-medicare-medicaid-services-releases-applied-behavior-analysis
- **Verified (search result):** HHS-OIG found improper fee-for-service ABA payments of at least:
  - $56M in Indiana (2019–20): https://oig.hhs.gov/reports/all/2024/indiana-made-at-least-56-million-in-improper-fee-for-service-medicaid-payments-for-applied-behavior-analysis-provided-to-children-diagnosed-with-autism/
  - $18.5M in Wisconsin
  - $77.8M in Colorado (2026 report): https://oig.hhs.gov/reports/all/2026/colorado-made-at-least-778-million-in-improper-fee-for-service-medicaid-payments-for-applied-behavior-analysis-provided-to-children
  - $45.6M in Maine (2026)
- **Verified (search result):** Indiana reclassified ABA provider types by risk level. Groups not recertified as high risk could not bill after July 1, 2025. https://www.in.gov/medicaid/providers/files/bulletins/BT2024194.pdf

### How it's handled today

- **Verified:** MACPAC (June 2026) says the burden "is often most acute for providers in small practices as well as other non-institutional providers… who… lack administrative support." Requirements vary by state:
  - Oregon and Pennsylvania require a full re-submitted application at revalidation.
  - Ohio mostly requires updates only, and aligns some providers to a 3-year cycle.
  - Pennsylvania estimates 30 days to process a revalidation.
  - Source: https://www.macpac.gov/wp-content/uploads/2026/06/Chapter-7-Provider-Enrollment-and-Credentialing-in-Medicaid.pdf
- **Verified (search result), vendor claim:** A 2025 Medallion-sponsored survey says 85% of organizations handle enrollment internally. https://prnewswire.com/news-releases/slow-credentialing-and-enrollment-are-draining-revenueand-most-healthcare-teams-arent-tracking-the-loss-according-to-medallion-report-302352239.html
- **Verified (search result):** A long tail of freelancers on Fiverr sells "Medicaid provider enrollment, revalidation, and credentialing" for home care agencies, for example https://fiverr.com/esthertay2/handle-medicaid-provider-enrollment-revalidation-and-credentialing. This is a signal that small agencies pay someone, cheaply.
- **Unverified:** At small agencies the work most likely falls to the owner or office manager, or to their billing company, using the state portal directly.

### Competitors

| Name | What they do | URL | Notes |
|---|---|---|---|
| Medallion | Credentialing and payer enrollment platform. Prepares, submits and tracks Medicare **and Medicaid** enrollments; "Revalidations" listed as a service | https://medallion.co/products/payer-enrollments | **Verified** (read) for Medicaid enrollment; revalidation listing **Verified (search result)**. Says it serves provider groups, health systems, digital health and RCM firms; no behavioral-health or home-care focus stated. Medallion's own analysis gives a ~60-day median enrollment turnaround (vendor claim). |
| Assured | "AI-native" credentialing and payer enrollment with AI agents; NCQA-certified CVO; $19M Series A (Insight Partners, July 2026), ~$25M total raised | https://www.withassured.com/ ; https://www.fiercehealthcare.com/finance/startup-assured-banks-19m-series-ai-native-credientialing-provider-enrollment | **Verified (search result)**. Named customers include Birches Health and Houston Methodist. The closest AI-native direct competitor. |
| Verifiable | Credentialing platform with a Provider Enrollment Manager | https://verifiable.com/enrollment | **Verified (search result)**, vendor claim |
| CertifyOS | National Shared Credentialing Program with UnitedHealthcare, Cigna and Centene (payer side) | https://hitconsultant.net/2026/09/23/certifyos-launches-national-shared-credentialing-program-unitedhealthcare-cigna-centene/ | **Verified (search result)**. Commercial payer credentialing, not state Medicaid revalidation. |
| Modio Health, Andros, symplr, HealthStream | Named as credentialing/enrollment competitors in Assured funding coverage | (Fierce article above) | **Verified (search result)** that they are named. Their individual Medicaid-revalidation features were not checked. |
| MantraComply | Describes an "AI-powered payer enrollment engine" | https://www.sourceforge.net/software/product/MantraComply/ | **Verified (search result)**, directory listing only |
| ProviderTrust | OIG and 43 state Medicaid exclusion lists plus license monitoring; home health is a target segment. Passport from $30/month + $0.35 per individual | https://www.providertrust.com/providers/ ; https://www.providertrust.com/passport-for-teams/ | **Verified (search result)**. Adjacent: compliance monitoring, not filing revalidations. |
| CAQH (ProView) | Commercial credentialing data hub; a WA Medicaid plan uses CAQH as its credentialing vendor | https://www.hca.wa.gov/assets/billers-and-providers/aba-provider-technical-assistance-february-27-2025.pdf | **Verified (search result)** for the WA mention only. No evidence that it files state Medicaid revalidations. |
| Freelancers (Fiverr) | Low-cost manual enrollment and revalidation for home care | https://fiverr.com/esthertay2/handle-medicaid-provider-enrollment-revalidation-and-credentialing | **Verified (search result)**. Shows a low price anchor. |

### Evidence for

- **Verified:** A national, deadline-driven, federally pushed revalidation wave is under way in 2026–2028 (CMS letters; Iowa through June 2028). High-risk categories overlap heavily with the target (attendant care, EIDBI/ABA, adult day, providers without an NPI).
- **Verified:** Failure is mostly *paperwork*, not fraud: 45% of Minnesota's cohort was cut for incomplete or inaccurate applications. That is a document-assembly, QA and deadline-tracking problem, which suits AI plus human review.
- **Verified:** Getting it wrong is catastrophic for the provider (termination and payment suspension). MACPAC names small, non-institutional providers as the group with the least administrative capacity.
- **Verified (search result):** The well-funded AI competitors (Assured, Medallion, CertifyOS) pitch physician groups, health systems, digital health and payers, not home care, ABA or HCBS agencies.

### Evidence against

- **Unverified (inference):** Outside the 2026–28 wave, revalidation is episodic (every 3–5 years). That makes recurring revenue hard unless the product grows into continuous enrollment-data hygiene: ownership changes, locations, NPI/taxonomy, exclusions, licenses.
- **Verified:** 916 Minnesota providers failed unannounced site visits, and the program-integrity push targets suspected fraud. Some would-be customers are bad actors, which brings reputational and compliance risk.
- **Verified (search result):** Medallion and Assured already list Medicaid enrollment and revalidation, and Fiverr sets a very low price anchor.
- Each state runs its own portal and its own forms and risk tiers (MACPAC). Scaling across states means per-state build work. This is **Verified** as a fact; the impact is my inference.

### Verdict

This is the best-timed idea, with the strongest primary-source evidence. CMS has made off-cycle revalidation a national 2026–2028 priority, and paperwork errors, not fraud, account for most failures among exactly the small HCBS and ABA providers MACPAC calls least resourced. The main risks are that the wave is temporary and that AI credentialing startups could move down-market. Start in one or two states that published aggressive timelines (for example PA, IA, MN, NY ABA).

---

## Idea 2: Underpayment recovery for small practices (% of recovered)

### Market size

| Metric | Value | Label / source |
|---|---|---|
| Share of US physicians in private practice, 2024 | 42.2% (60.1% in 2012) | **Verified (search result)**: AMA, https://www.ama-assn.org/practice-management/private-practices/smaller-share-doctors-private-practice-ever |
| Share of physicians in practices with ≤10 physicians, 2024 | 47.4% (61.4% in 2012) | **Verified (search result)**: AMA (same source family) |
| PCP practice *sites* with ≤5 PCPs (2010 NPI data) | 88.9% of sites | **Verified (search result)**: AAFP, https://www.aafp.org/afp/2014/0815/od3.html (old data) |
| Number of small/independent practices (count) | **Not found** | AMA reports shares of physicians, not counts of practices. **Unverified:** likely in the low hundreds of thousands of practice entities. NPPES or AMA microdata would be needed. |

### Size of the problem (spend signal)

- **Verified:** In an MGMA Stat poll (Feb 11, 2025; n=193), 30% of practices audit payer payments against contracted rates monthly, 18% quarterly, 30% annually, and 23% "other". Respondents cited "lack of effective auditing tools" and trouble "loading contracts". One said: "It's ridiculous how often [payer] payments are incorrect." https://www.mgma.com/mgma-stat/regular-auditing-of-payer-payments-crucial-to-ensure-accurate-reimbursement
- **Verified:** HFMA (Nathan Kaufman, Nov 30, 2026) cites:
  - A 2008 AMA report card: UnitedHealthcare paid ~62% of services at the contracted rate, Aetna ~71%.
  - A 2023 Kodiak/Crowe study: ~8 cents of every dollar billed to commercial insurers is never paid or is clawed back (≈2¢ bad debt, 3¢ final denials, 3¢ takebacks).
  - A rule of thumb that a yield-to-contract below 90% signals a significant revenue-cycle problem.
  - Underpayments often post as zero-balance and are easy to miss.
  - Source: https://www.hfma.org/payment-reimbursement-and-managed-care/how-health-insurers-underpay-hospitals-and-physicians-and-what-providers-can-do-about-it/
- **Verified, vendor claim:** MD Clarity says most recovery vendors work on pure contingency, typically **20–35% of recovered revenue**. https://www.mdclarity.com/comparison/best-healthcare-underpayment-recovery-services
- **Verified (search result), vendor claims:** Other recovery firms advertise 10–20% or 10% contingency. Commercial underpayment estimates range from 1% to 11% of net revenue depending on specialty. These figures are not independently verified.

### How it's handled today

- **Verified:** Mostly ad hoc. Under half of practices audit monthly or quarterly (MGMA). Some rely on manual processes because their PM/EHR cannot load contracts.
- **Verified (search result):** Billing companies and offshore RCM firms sell underpayment analysis to small practices, for example Medical Billing Wholesalers and AnnexMed (table below).
- **Unverified:** Many small practices do not have a machine-readable copy of their commercial fee schedules. Getting the contract is the first barrier.

### Competitors

| Name | What they do | URL | Notes |
|---|---|---|---|
| Rivet | Payer contract modeling and payment variance detection (under- and overpayments), recovery projects, CSV export for payer disputes | https://www.rivethealth.com/payment-variance-detection | **Verified** (read). Says it supports "practices from a few providers to hundreds"; specialty pages (GI, cardiology, ortho). Testimonial: $653K contract interpretation difference (vendor claim). **The most direct competitor for small/specialty practices.** |
| MD Clarity (RevFind, PayerMonitor) | Underpayment detection software plus a managed recovery service | https://www.mdclarity.com/revfind | **Verified** (read their comparison pages; vendor-authored rankings put MD Clarity first) |
| Experian Health Contract Manager / Contract Analysis | Compares expected vs actual allowed, flags variances, supports appeals; analysts maintain fee schedules | https://www.experian.com/healthcare/products/audit-payers | **Verified** (read). Lists **medical groups** as well as health systems. |
| Waystar (Revenue Capture) | Underpayment and recoupment detection inside its clearinghouse/RCM platform | https://www.waystar.com/our-platform/revenue-capture/ | **Verified (search result)**. Hospital-focused. Fierce Healthcare reports an AI recoupment tool that found $32M at one $4B system: https://www.fiercehealthcare.com/health-tech/waystar-builds-out-ai-solution-uncover-lost-revenue-payer-takebacks |
| FinThrive | Denials and Underpayments Analyzer plus Contract Manager | https://finthrive.com/news/finthrive-debuts-denials-and-underpayments-analyzer-a-unified-solution-for-denials-and-underpayments-at-hfma-2025 | **Verified (search result)** via MD Clarity listing. Enterprise. |
| R1 RCM / Cloudmed | Contingency zero-balance underpayment recovery | https://www.r1rcm.com/solutions/underpayment-recovery | **Verified (search result)**. Large systems. |
| Revecore, BESLER, PMMC, Aspirion, Knowtion Health, EnableComp, CorroHealth | Hospital-focused contingency underpayment and denial recovery | https://revecore.com/solutions/underpayments/ ; https://www.besler.com/services/revenue-integrity-services/ ; https://www.pmmconline.com/solutions/underpayment-recovery-services ; https://www.aspirion.com/ ; https://www.knowtionhealth.com/what-we-do ; https://www.enablecomp.com/ ; https://www.corrohealth.com/ | **Verified (search result)** via MD Clarity lists (vendor-authored). Mostly hospitals, so less overlap. |
| AnnexMed | Remit reconciliation and underpayment recovery, hybrid US/offshore team | https://annexmed.com/underpayment-analysis-recover | **Verified (search result)** via MD Clarity. Targets mid-market practices and physician groups. |
| Medical Billing Wholesalers | Underpayment recovery service for small practices, offshore labor | https://www.medicalbillingwholesalers.com/revenue-cycle-services/back-office/underpayment-recovery-services | **Verified (search result)** via MD Clarity. Targets small practices directly. |
| MDaudit | AI billing-compliance and revenue-integrity monitoring; detects anomalies in billing and denials | https://mdaudit.com/who-we-serve/ | **Verified (search result)** that it exists. Underpayment detection specifically **Unverified**. |
| Health Rev Partners | (as named by founders) | — | **Not found** in search. Do not list as a competitor. |
| Trajecsys, Cedar | (as named by founders) | — | Not checked. **Unverified:** from memory, Trajecsys is clinical-education tracking and Cedar is patient payments. Neither is known to do payer underpayment recovery. Excluded. |

### Evidence for

- **Verified:** Payers measurably short-pay (HFMA/Kodiak). Most practices do not audit monthly, and they cite a lack of tools (MGMA).
- **Verified, vendor claim:** Contingency pricing (10–35%) is an accepted model, so the "% of recovered" business model is market-normal.
- **Unverified:** LLMs are well suited to reading messy commercial contracts and fee schedules and matching them to 835 remits. That is the hardest step for small practices, which lack loaded contracts.

### Evidence against

- **Verified:** The space is crowded. Rivet explicitly serves small, multi-specialty practices, Experian sells to medical groups, and offshore billing firms already sell underpayment recovery to small practices.
- **Verified:** Independent practice is shrinking: private practice share fell from 60.1% to 42.2% between 2012 and 2024. The customer base consolidates into hospital, PE and large-group ownership, where enterprise vendors already sell.
- **Unverified (inference):** Recovered dollars per small practice may be small, so contingency revenue per customer is low relative to the onboarding cost (getting contracts, 835 data access and a BAA).
- **Unverified:** Payer contracts may limit how far back you can dispute (timely appeal windows), which caps recoverable history.

### Verdict

The problem is real and well documented, but this is the most crowded of the five ideas, with direct small-practice competitors (Rivet, AnnexMed, Medical Billing Wholesalers, Experian). An AI angle would need a sharp wedge, such as instant contract ingestion for practices with no loaded fee schedules, or a specialty niche, to be defensible.

---

## Idea 3: Nursing homes, faster approval of Medicaid-pending residents' long-term-care applications

### Market size

| Metric | Value | Label / source |
|---|---|---|
| Federally certified nursing facilities | "nearly 15,000"; 1.2M residents | **Verified (search result)**: KFF, https://www.kff.org/medicaid/issue-brief/5-key-facts-about-nursing-facilities-and-medicaid/ |
| Nursing homes (NF + SNF), Sept 2022 | 15,151 | **Verified (search result)**: ASPE, https://aspe.hhs.gov/sites/default/files/documents/fd593ae970848e30aa5496c00ba43d5c/aspe-data-brief-ownership-snfs.pdf |
| Residents with Medicaid as primary payer | >60% (KFF: 0.63 in 2024; 0.62 in 2023) | **Verified (search result)**: KFF, https://www.kff.org/other/state-indicator/distribution-of-certified-nursing-facilities-by-primary-payer-source/ |
| SNFs that are part of a chain | 66.2% (ASPE 2022); 58.2% owned or leased by multi-facility orgs (KFF 2016) | **Verified (search result)**: ASPE above; KFF 2016 report https://www.kff.org/medicaid/report/nursing-facilities-staffing-residents-and-facility-deficiencies-2009-through-2016/ |
| Independent (non-chain) facilities | ~5,000 | **Unverified**: my arithmetic, 15,151 × (1 − 0.662) |
| Number or share of residents who are "Medicaid pending" at any time | **Not found** | No national statistic located |

### Processing delays (spend signal)

- **Verified:** Illinois Auditor General (CY21–23 audit, released 2025): on average 41 days from application to decision, and 11 of 50 sampled LTC applications (22%) pending past the required number of days. Backlog reports "all indicated applicants were not receiving their determinations… timely, particularly after the end of the Public Health Emergency." https://www.auditor.illinois.gov/Audit-Reports/Performance-Special-Multi/Performance-Audits/2025_Releases/25-Medicaid-LTC-Eligibility-Perf-Highlights.txt
- **Verified (search result):** Federal rules require a determination within 45 days (90 for disability). In 2022 CMS worked with Missouri on a pending-application backlog mitigation plan. https://jdsupra.com/legalnews/ongoing-delays-in-the-medicaid-8146225
- **Verified (search result):** Kansas had 11,585 pending applications in 2016 (7,724 over 45 days). A 2025 KanCare report showed 1,047 pending over 45 days. https://www.kcur.org/health/2016-07-25/no-advance-medicaid-payments-to-kansas-nursing-homes-leaving-some-struggling
- **Verified (search result):** A 2026 Kentucky state audit found the Cabinet did not properly manage Medicaid eligibility for nursing homes. https://skillednursingnews.com/2026/04/state-audit-reveals-years-of-missed-nursing-home-inspections-medicaid-eligibility-failures/
- **Verified:** Montana (KFF Health News, Mar 2024; assisted living rather than nursing homes): Medicaid payment delays of "a few weeks to more than six months"; one operator owed ~$150K took bank loans at 8%. https://kffhealthnews.org/aging/montana-medicaid-unwinding-health-care-providers-payment-disruptions/
- **Verified:** **The policy tailwind.** The 2025 reconciliation law (H.R. 1, Sec. 71112) cuts retroactive Medicaid coverage from 90 days to **2 months for traditional enrollees (which includes most nursing-home applicants) and 1 month for expansion adults, effective January 1, 2027.** It also caps home equity at $1,000,000 from Jan 1, 2028. https://www.kff.org/report-section/health-provisions-in-the-2025-federal-budget-reconciliation-law-medicaid/
  - **Unverified (inference):** From Jan 2027, a late *filing* costs the facility unrecoverable days, so speed of submission matters more.
  - Precision Medicaid already markets this angle (vendor claim, page read).

### How it's handled today

- **Unverified:** In-house business office managers and social services staff help families file. Chains have centralized business offices.
- **Verified / Verified (search result):** Outsourced Medicaid-application firms (several working for facilities), elder-law attorneys, and SNF software (CoreCare). See the table below.
- **Verified (search result):** Medicaid planning firms like Senior Planning Services say they are paid commissions by care providers. https://seniorplanning.org/?p=40

### Competitors

| Name | What they do | URL | Notes |
|---|---|---|---|
| CoreCare | SNF software (YC, founded 2019). "CoreCare Revenue" covers Medicaid applications, eligibility and forms; Ohio MITS integration (2022); says "thousands of SNFs" use it to "manage Medicaid applications"; also PASRR (CoreCare Admit) and AI Pre-Admit | https://ycombinator.com/companies/corecare ; https://www.businesswire.com/news/home/20220725005249/en | **Verified (search result)**, vendor claims; BusinessWire blocked (403). **The most important competitor found for this idea.** |
| Precision Medicaid, LLC | Does facilities' long-term-care Medicaid applications: screens applicants, meets families, triages. Owned by a board-certified elder-law attorney; agreement cancellable anytime; claims "thousands of Medicaid applications without denials" | https://www.dhclaw.com/reports/precision-medicaid.cfm | **Verified** (read), vendor claim |
| CBIZ (K&A) | Long-term institutional Medicaid application assistance "for almost 20 years" | https://www.kaconsults.com/ | **Verified (search result)**. The old CBIZ URL redirects there. |
| Comprehensive A/R Solutions | LeadingAge NY business partner; launched a "CMA Comprehensive Medicaid Applications" service for facilities | https://www.leadingageny.org/topics/coronavirus/supplier-resources1/comprehensive-ar-solutions/comprehensive-a-r-solutions-a-leadingage-ny-business-partner-announces-new-medicaid-applications-service/ | **Verified (search result)**; page 403 when fetched |
| RES Systems (Revenue Enhancement Services) | Hospitals and nursing homes since 2000; tracks Medicaid approvals to billability with NYC HRA | https://yespress.io/res | **Verified (search result)**, vendor claim |
| Senior Planning Services | Medicaid LTC application and placement for families; paid commissions by care providers; NavigAid product in NY/NJ/PA/CT/RI/MA | https://seniorplanning.org/?p=40 | **Verified (search result)** |
| Island Medicaid Consulting | Nursing-home Medicaid applications (NY) | https://www.alignable.com/massapequa-ny/island-medicaid-consulting | **Verified (search result)**, directory listing only |
| ExaCare AI | AI agents for SNF admissions and referrals; $30M Series A (Insight Partners, Oct 2025); >1,500 facilities | https://skillednursingnews.com/2025/10/exacare-secures-30m-in-series-a-funding-for-ai-tools-streamlining-nursing-home-admissions/ | **Verified (search result)**. Not shown to do Medicaid applications, but it is the AI incumbent at the admissions moment, where payer source is decided. |
| Qatalyst Health | AI platform for LTC/SNF; directory keywords include "automated form completion" and "Medicaid billing" | https://app.dealroom.co/companies/qatalyst_health | **Unverified** (directory only) |
| Elder law attorneys | Medicaid planning for families ("several thousand dollars") | https://www.caring.com/caregivers/medicaid-planning-service | **Verified (search result)** |
| Harmony Healthcare International | SNF consulting (Medicare appeals, quality, MDS) | https://es.slideshare.net/HarmonyHealthcareInternational/how-to-review-medicare-appeals-in-the-snf | Exists (**Verified, search result**). A Medicaid-pending service is **not found**. |
| "Medicaid Done Right", Amerinet, TruBridge, Change Healthcare/Optum | (as named by founders) | — | "Medicaid Done Right": **not found**. Others: **not checked**. Do not list. |

### Evidence for

- **Verified:** Large, concrete customer set (~15k facilities, >60% Medicaid). State processing delays and backlogs are documented in IL, MO, KS and KY.
- **Verified:** The Jan 1, 2027 retroactive-coverage cut makes a filing delay directly cost facility revenue. That is a new, dated urgency.
- **Verified:** Facilities already pay outside firms for this (Precision Medicaid, CBIZ K&A, Comprehensive A/R Solutions, RES).

### Evidence against

- **Verified (search result):** CoreCare, YC-backed and claiming "thousands of SNFs", already sells Medicaid application software. ExaCare ($30M) owns the AI admissions workflow and could expand.
- **Verified:** In a June 2026 Skilled Nursing News payer survey (small sample), only 12.5% named payment delays as their top Medicaid concern, versus 31.3% for rate cuts and 18.8% each for eligibility/redetermination churn and denials/audits. Medicare Advantage was the top pressure overall (56.3%). https://skillednursingnews.com/2026/06/snn-payer-survey-56-of-nursing-home-providers-cite-medicare-advantage-as-top-pressure/
- **Verified (search result):** About two-thirds of SNFs are chain-affiliated, which likely means centralized business offices and enterprise purchasing.
- **Unverified (inference):** The bottleneck is often state caseworkers and family-supplied financial documents (5-year look-back). Software cannot speed up the state, only the completeness of the submission.

### Verdict

This is a real, recurring and newly sharpened pain, because the retroactive-coverage cut takes effect Jan 2027. But a funded software incumbent (CoreCare) and several service firms already exist, and operators rank it below rates and Medicare Advantage. It is viable mainly as a tech-enabled service for independent facilities (~5k, Unverified) in states with documented backlogs.

---

## Idea 4: MIPS quality reporting for solo/small practices

### Market size (CMS primary data)

All rows from **Verified** CMS 2024 QPP Participation and Performance Results At-a-Glance (May 2026): https://qpp.cms.gov/content-management/resources/document/3aed5776-5425-4d83-abed-23790233599e/download/file (redirects to a CloudFront PDF).

| Metric (2024 performance year / 2026 payment year) | Value |
|---|---|
| Clinicians receiving a MIPS payment adjustment | **520,035** (down from 698,883 in 2021, 624,209 in 2022 and 541,421 in 2023) |
| Non-reporting clinicians (didn't submit, still adjusted) | 30,737 overall (5.91%) |
| Non-reporting rate, small practices (≤15 clinicians) | **26.51%** |
| Non-reporting rate, solo practitioners | **50.62%** |
| Small practices: max negative (−9%) / negative / neutral / positive | 7.43% / 13.39% / 17.83% / 61.34% (20.15% + 41.19%) |
| Solo: max negative / negative | **16.62% / 20.88%** |
| Payment adjustment range | −9% to **+1.05% maximum positive** (budget neutrality; the exceptional-performance bonus expired after the 2022 performance year) |
| Individual-reporting clinicians who did not report | 22,121 of 43,146 |
| Rural clinicians | 58,285 |
| MVP uptake | 86,176 registered; 36,383 reported an MVP; 11,610 scored via MVP |

- **Verified:** AMA (June 16, 2025): for the 2025 payment year, based on 2023 data, **49% of solo physicians, 29% of small practices and 18% of rural practices were penalized**, and 29% of solo practices got the maximum −9%. https://www.ama-assn.org/practice-management/payment-delivery-models/mips-penalties-once-again-hit-smaller-practices-hardest
- **Unverified:** The total number of MIPS-eligible clinicians *in small practices* was not found as a single figure. It is derivable from the CMS QPP Experience public-use file: https://catalog.data.gov/dataset/quality-payment-program-experience-2024-01-01

### Current rules for 2026/2027 (Verified)

- **Verified:** CMS CY2027 PFS QPP Fact Sheet (hosted by AMA, text extracted):
  - Performance threshold stays at **75 points through the CY2028 performance period**.
  - **Traditional MIPS sunsets after CY2030.** From CY2031, MVPs are mandatory for non-APM clinicians.
  - Virtual groups can report MVPs from CY2029.
  - New "MIPS core measure" requirement, from which **small practices are exempt**.
  - Max negative adjustment remains −9%.
  - Source: https://www.ama-assn.org/system/files/2027-qpp-final-rule-fact-sheet.pdf
- **Verified (search result):** 21 MVPs were finalized for 2026, and 3 new MVPs (Diabetic Disease, Hospitalist, Hypertension) for 2027. https://www.hfma.org/wp-content/uploads/2026/12/510163-CY-2027-Physician-Fee-Schedule-Final-Rule-Summary-Part-III-–-Quality-Payment-Program.pdf ; https://www.govinfo.gov/content/pkg/FR-2025-11-05/html/2025-19787.htm
- **Verified (search result):** Small practices get automatic Promoting Interoperability reweighting, and only small practices may report quality via Medicare Part B claims (free, built into billing). https://documents.cap.org/documents/2026-mips-claims-based-reporting-fact-sheet.pdf

### How it's handled today

- **Verified (search result):** Options are:
  - EHR-embedded reporting (for example an Eyefinity help page): https://help.eyefinity.com/omew/MIPS/hardship.htm
  - Qualified registries and QCDRs, including specialty-society registries such as ACR (https://www.acr.org/qcdr), ACEP CEDR (https://www.acep.org/cedr/qcdrs) and AAO-HNS Reg-ent (https://landing.entnet.org/reg-ent-for-quality-mips-reporting)
  - Free Part B claims reporting for small practices
  - Hardship exceptions
- **Verified (search result):** CMS's free Small, Underserved, and Rural Support (SURS) technical assistance ended **Feb 15, 2022**. MGMA and AAFP have lobbied for a SURS extension. https://www.mgma.com/press-statements/february-2-2022-mgma-statement-on-the-introduction-of-the-surs-extension-act-2
- **Verified:** Cost of participation: $12,811 per physician per year and >200 staff hours per physician (2019 data, JAMA Health Forum, reported by HFMA in 2021). https://www.hfma.org/payment-reimbursement-and-managed-care/macra/study-quantifies-the-cost-to-physician-practices-of-participat

### Competitors

| Name | What they do | URL | Notes |
|---|---|---|---|
| MDinteractive | Qualified registry: **$389 / $439 / $499 per clinician** for 1/2/3 categories; QRDA conversion $250/NPI; consulting by quote | https://mdinteractive.com/services-and-pricing | **Verified** (read). Sets the price ceiling. |
| Healthmonix (MIPSpro) | Registry/QCDR; PT/OT/ortho tier from $289 + $300 implementation | https://healthmonix.com/pt-ot-ortho-pricing/ | **Verified (search result)** for pricing. The "MIPSpro" product name is **Unverified**. |
| Specialty-society QCDRs (ACR, ACEP CEDR, Reg-ent) | Society-run registries, often bundled with membership | see links above | **Verified (search result)** |
| EHR vendors | Built-in eCQM and MIPS submission | e.g. https://help.eyefinity.com/omew/MIPS/hardship.htm | **Verified (search result)** for one example |
| CMS (free) | Part B claims reporting, automatic reweighting, hardship exceptions | https://qpp.cms.gov | **Verified (search result)** |
| Patient360 | (as named by founders) | — | **Not found** as a QCDR in search. Do not list. |

### Evidence for

- **Verified:** Penalties concentrate in solo and small practices: 37.5% of solo clinicians and 20.8% of small-practice clinicians were negative for the 2026 payment year. Half of solo clinicians don't report at all.
- **Verified:** A forced migration (traditional MIPS ends after 2030; MVP-only from 2031) creates a dated reason to buy. Free CMS TA (SURS) ended in 2022.

### Evidence against

- **Verified:** The **upside is capped at +1.05%**, so the value proposition is penalty avoidance only (up to −9% of Part B). Medicare revenue at many small practices is modest, so dollars at stake per clinician are limited (Unverified for any specific practice).
- **Verified:** Registries already sell at **$289–$499 per clinician per year**, and claims reporting is free for small practices. That leaves a low price ceiling.
- **Verified:** The eligible pool is shrinking (698,883 → 520,035 adjusted clinicians, 2021–2024).
- **Verified (search result):** Policy risk:
  - MedPAC recommended eliminating MIPS (2018) and still calls it "fundamentally flawed" (Oct 2026 materials): https://www.medpac.gov/wp-content/uploads/2026/10/Tab-E-Clinician-quality-programs-Oct-2026.pdf
  - 2026 bills would replace MIPS: H.R. 8622; the AMA-backed Patients First Act H.R. 9693 (https://www.ama-assn.org/practice-management/payment-delivery-models/get-rid-medicare-s-massive-red-tape-patients-first-act); MGMA proposal (https://www.physicianspractice.com/view/mgma-urges-congress-to-overhaul-medicare-physician-payment-scrap-mips-tournament-scoring). Status of these bills is **Unverified**.
- **Unverified (inference):** Solo non-reporters may be disengaged or near retirement, so they are a hard group to sell to.

### Verdict

The evidence is strong, and it mostly points **against** this idea. The pain is real for solo practices, but the maximum bonus is ~1%, incumbents charge under $500 per clinician, the pool is shrinking, and the program itself may be repealed or replaced. This is the weakest commercial case of the five.

---

## Idea 5: Clinical research sites, invoicing and budget recovery from sponsors

### Market size

| Metric | Value | Label / source |
|---|---|---|
| Active principal investigators worldwide (2020, from FDA Form 1572 filings) | 32,077 | **Verified (search result)**: Applied Clinical Trials / Tufts CSDD, https://www.appliedclinicaltrialsonline.com/view/tracking-change-in-the-global-investigative-site-landscape |
| Share of sites in North America | 45–65% | **Verified**: Tufts CSDD via Clinical Leader (Oct 20, 2026), https://www.clinicalleader.com/doc/the-site-landscape-is-evolving-but-how-tufts-csdd-shares-new-findings-0001 |
| Site mix (survey of ~1,090 sites) | 48.1% AMC-affiliated; **45.2% independent/part-time**; 6.7% network-affiliated | **Verified** (same) |
| Count of US clinical research sites | **Not found** | **Unverified:** likely low tens of thousands of investigator sites, with only a few thousand independent sites running trials as a real business |
| Sites with < $1M gross revenue | 37% | **Verified**: SCRS 2023 Site Landscape Survey (SCRS Site Finances Whitepaper 2024, text extracted), https://myscrs.org/wp-content/uploads/2024/08/Site-Finances-Whitepaper-2024.pdf |

### Size of the problem (spend signal)

- **Verified:** SCRS 2023 Site Landscape Survey (from the 2024 whitepaper):
  - 38% of sites had a profit decline in 2023.
  - **73% of sites have more than 5% of their earned revenue withheld.**
  - 30% receive quarterly payments (76% prefer monthly).
  - 88% say screen failures are not sufficiently covered.
  - Source: https://myscrs.org/wp-content/uploads/2024/08/Site-Finances-Whitepaper-2024.pdf
- **Verified:** SCRS/Greenphire global survey (760 sites, ~¾ US; Dec 2016–Feb 2017):
  - Only 35% use a CTMS for accounts receivable; 60% use paper or Excel; 5% don't track AR.
  - Half generate invoices by hand.
  - 48% of accounting staff also see study patients.
  - ~40% of US sites call slow payment a primary operating concern.
  - 66% had less than 3 months of operating cash (2016).
  - Source: https://myscrs.org/wp-content/uploads/2024/08/Site-Payments-and-Patient-Reimbursements-Global-Perspective.pdf (old data)
- **Verified (search result):** In the 2018 SCRS survey, 64% of sites had less than 3 months of cash. https://clinicaltrialsarena.com/?p=60532
- **Unverified** (search snippet only; the CenterWatch page returned 404): WCG PharmaSeek estimated that independent sites fail to collect ~$3,500 in sponsor/CRO payments per study, 15% of it due to inadequate invoicing.
- **Verified:** SCRS published a Site Invoiceables Toolkit (Dec 19, 2022) because "unfunded, yet essential, study activities are a longstanding problem." https://myscrs.org/press/scrs-presents-new-invoiceables-toolkit-for-clinical-research-site-community

### How it's handled today

- **Verified:** At independent sites, mostly spreadsheets and manual invoices (SCRS 2017). AMCs use enterprise CTMS like OnCore with central billing offices; university SOPs show OnCore generating invoiceable items: https://kb.wisc.edu/136759
- **Verified:** Some sites buy outsourced billing services (CRB, BRANY, WCG; see below). Sponsors increasingly automate payments through Greenphire and IQVIA CTFS.

### Competitors

| Name | What they do | URL | Notes |
|---|---|---|---|
| CRIO (Clinical Research IO) | eSource with a Financial Management module; visits automatically generate receivables and invoiceable items | https://clinicalresearch.io/ ; https://www.biospace.com/b-clinical-research-io-b-unifies-esource-with-financial-management-for-sites | **Verified** (read; 2017 announcement) |
| Clinical Research Billing (CRB) | South Florida firm (launched ~2015) that sets up CTMS, negotiates budgets and invoices for screen fails, unscheduled visits and past-due items. Used CRIO to find missed billables and invoice sponsors retroactively | https://clinicalresearch.io/resources/clinical-research-billing-partners-with-crio-to-unlock-hidden-revenue-and-increase-site-valuation/ ; https://myscrs.org/press/clinical-research-billing-global-impact-partner/ | **Verified** (CRIO case study read); founding details **Verified (search result)** (ACRP 2015). **A direct services competitor doing exactly idea 5.** |
| Advarra (OnCore CTMS via its 2019 Forte acquisition; Research Billing & Finance services) | Enterprise CTMS; billing assessments that "uncover revenue leakage"; coverage analysis; budget negotiation staffing | https://www.advarra.com/solutions/sites/strategic-enablement-services/research-billing-solution/ | **Verified** (read). Forte acquisition **Verified (search result)**: https://www.outsourcing-pharma.com/Article/2019/09/05/Advarra-to-acquire-CTMS-provider-Forte |
| RealTime eClinical (RealTime-CTMS) | CTMS Accounting module for sponsor payments; SitePay for stipends | https://realtime-eclinical.com/?p=24269 | **Verified (search result)**, vendor blog |
| WCG | Financial management services for sites, including billing and AR management | https://www.wcgclinical.com/solutions/financial-management/ | **Verified (search result)** |
| BRANY | Outsourced research billing and collections, including taking over problem studies | https://www.brany.com/?p=1240 | **Verified (search result)** |
| Greenphire | Sponsor-side Clinical Finance Suite: automated invoicing and site payments | https://www.clinicalleader.com/doc/greenphire-clinical-finance-suite-site-payments-0001 | **Verified (search result)**. Sponsor-side, but it reduces the need for site invoicing. |
| IQVIA CTFS Site Payments | Sponsor/CRO site-payment platform | https://www.iqvia.com/solutions/technologies/clinical-trial-financial-suite/ctfs-site-payments | **Verified (search result)** |
| Bioclinica Site Payments BPO | Outsourced investigator payments (sponsor-side) | https://www.clinicalleader.com/doc/site-payments-business-process-outsourcing-bpo-service-0001 | **Verified (search result)** (2018) |
| Florence | (as named by founders) | — | Exists (eRegulatory/eBinders, **Unverified**). No site-finance evidence found. |
| Remarque, Stratevi | (as named by founders) | — | Stratevi **not found**. Remarque **not checked**. Do not list. |

### Evidence for

- **Verified:** Sites are financially fragile (low cash, profit declines, 73% with >5% of earned revenue withheld). AR is mostly manual, and SCRS itself treats missed invoiceables as an industry problem.
- **Verified:** Firms like CRB, BRANY and WCG sell this as a service, which shows willingness to pay.

### Evidence against

- **Verified:** About half of sites are AMCs with enterprise CTMS (OnCore) and billing offices. Independent sites are often tiny (37% under $1M revenue).
- **Verified:** CTMS and eSource vendors (CRIO, RealTime, OnCore) bundle finance. Sponsor-side payment automation (Greenphire, IQVIA) is reducing invoicing volume.
- **Unverified:** The ~$3,500 per-study leakage figure, if accurate, is small per customer. The bigger lever is budget negotiation (screen-fail coverage, start-up fees), which is expertise-heavy.
- **Verified:** Most quantitative evidence is old (2016–2018) or vendor-sourced. There is no verified US site count.

### Verdict

The pain is real but the evidence is thin and dated. The segment is small and fragmented (independent sites, many under $1M revenue), and a services firm (CRB) plus CTMS vendors with finance modules (CRIO, RealTime, Advarra) already cover it. It is better as a later expansion than a starting wedge, unless the founders have direct site-network access.

---

## Cross-idea comparison

| Idea | Potential customers (count) | Current spend signal | Competitive intensity | Evidence strength | Timing |
|---|---|---|---|---|---|
| 1. Medicaid revalidation (HCBS/ABA/BH) | No national agency count. 12,234 HHAs; 83,586 BCBAs (individuals); 5,583 high-risk providers in MN alone | Medium: freelancers, billing firms, credentialing vendors; 85% in-house (vendor survey) | **Medium**: funded AI credentialing players (Assured, Medallion) focus on physician groups, digital health and payers, not HCBS/ABA | **High** (CMS letters, MN outcomes, MACPAC, OIG, all primary) | **Very strong**: national push 2026–2028 |
| 2. Underpayment recovery | 47.4% of physicians in ≤10-physician practices; practice count not found | High: contingency 10–35% is an established model | **High**: Rivet, MD Clarity, Experian, AnnexMed, Medical Billing Wholesalers, plus hospital-focused firms | Medium-high (MGMA, HFMA; much vendor data) | Neutral; independent practices shrinking |
| 3. Medicaid-pending (nursing homes) | ~15,000 facilities (~5,000 independent, Unverified); >60% Medicaid residents | Medium: outsourced application firms and software exist | **Medium-high**: CoreCare (YC, "thousands of SNFs"), service firms, ExaCare adjacent | Medium (state audits; no national pending data; one survey ranks it low) | Strong: retroactive coverage cut Jan 1, 2027 |
| 4. MIPS reporting (small practices) | 520,035 adjusted clinicians (all sizes, declining); small-practice share not tabulated | Low: $289–$499 per clinician; free claims option | **High** (registries, QCDRs, EHRs, free CMS options) | **High, but negative** (CMS primary data) | Weak: +1.05% max upside; repeal/replace bills; MVP-only from 2031 |
| 5. Clinical research site finance | Not found (US); 45.2% of surveyed sites independent; 37% <$1M revenue | Medium: CRB, BRANY, WCG services; CTMS finance modules | Medium-high (CRIO, RealTime, Advarra, CRB, WCG) | **Low-medium** (data from 2016–18 or vendors) | Neutral |

**Ranking on evidence:** 1 > 3 > 2 > 5 > 4. Idea 4's evidence is strong, but most of it argues against the idea.

---

## Still unverified (to check next)

1. National count of Medicaid-enrolled HCBS/personal-care, ABA and behavioral-health **agencies**. Possible sources: T-MSIS/TAF provider files, state enrollment rosters, or NPPES taxonomy counts (e.g. 103K00000X behavior analyst; 251E00000X home health; 253Z00000X in-home supportive care).
2. Which states have formally adopted 2026–2028 off-cycle revalidation plans, and which provider types they list (CA, ND, VT posted; many not public). Possible sources: Becker's (blocked) and state Medicaid bulletins.
3. Whether Medallion and Assured actually serve home care, HCBS or ABA agencies, and at what price (Medallion has a /pricing page; not checked).
4. Number of US independent physician practices (count, not share). Typical small-practice underpayment rate from a non-vendor source.
5. Rivet, MD Clarity and Experian pricing for small practices.
6. National data on how many nursing-home residents are Medicaid pending and for how long, and facility bad-debt write-offs from denied or late applications (possible sources: AHCA/NCAL, CMS cost reports). AHCA/NCAL positions were not found.
7. CoreCare's current product scope and pricing for Medicaid applications (BusinessWire 403; the search budget ran out before checking its site).
8. The CMS 2023/2024 QPP Experience public-use file, to count MIPS-eligible clinicians in small practices. Status of H.R. 8622 and H.R. 9693.
9. Healthmonix product name ("MIPSpro") and full price list. Whether "Patient360" is a real QCDR.
10. US count of active clinical research sites (Tufts CSDD regional tables, FDA BMIS 1572 data). Current (2024–26) SCRS data on missed invoiceables. Confirmation of the WCG PharmaSeek $3,500-per-study figure (CenterWatch 404).
11. Florence, Remarque, TruBridge, Change Healthcare/Optum, Amerinet: not checked. Health Rev Partners, Stratevi, "Medicaid Done Right" and Patient360: not found.
12. Effect of the Jan 1, 2027 retroactive-coverage cut on nursing-home applicants specifically. KFF confirms the provision and date but not its LTC-specific handling; check state implementation guidance.

---
**Cross-check (2026-12-09, separate search) of the two load-bearing Idea 1 claims:**
- **CMS revalidation push: confirmed.** On April 23, 2026, the CMS Administrator wrote to all governors, with a companion State Medicaid Director letter. States had 10 business days to say whether they would do a fast revalidation of high-risk providers, and 30 days to submit a two-year strategy. Maine filed its plan on 2026-06-05 and Missouri announced one; California's DHCS response is public. Sources: https://ccf.georgetown.edu/2026/04/24/governors-and-state-medicaid-directors-get-a-new-assignment-from-dr-oz-quickly-recertify-high-risk-providers/ , https://www.maine.gov/dhhs/oms/providers/provider-enrollment-revalidation/off-cycle-revalidation-plan , https://www.nixonpeabody.com/insights/alerts/2026/04/28/cms-announces-nationwide-medicaid-provider-revalidation-initiative , https://www.dhcs.ca.gov/vi/file/response-to-cms-on-provider-revalidation-strategy/
- **Minnesota outcome: confirmed.** Of 5,583 high-risk providers, 2,061 were revalidated and 3,411 (61%) were notified of disenrollment, by the May 31, 2026 deadline. Reasons: 2,491 incomplete or inaccurate administrative data (about 45% of all providers reviewed), 916 failed site visits, 4 failed background studies. 59 were referred to the OIG. Sources: https://mn.gov/dhs/assets/one-pager-mn-revalidate-2026_tcm1053-751966.pdf , https://content.govdelivery.com/accounts/MNDHS/bulletins/41a6cae , https://www.beckershospitalreview.com/finance/61-of-high-risk-minnesota-medicaid-providers-face-disenrollment-amid-2b-threat-to-program/
