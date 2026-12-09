# Pricing research: what customers pay today for each candidate job

**Date:** 2026-12-09
**Part 3 of the back-office research. Purpose:** find out what small providers currently pay (to outsourced services, software, consultants, and government) for each of the five candidate jobs, so we can anchor our own pricing.

## Method

- Web searches (standard and extended) plus direct page fetches of vendor pricing pages, review/directory sites, public-entity documents (university fee schedules, hospital-district board packets, Federal Register), trade press, and forums.
- **Every number below cites a URL.** Source-type labels:
  - `public pricing page`: the vendor's own price list.
  - `review site`: G2, Capterra, Software Advice, GetApp, SourceForge.
  - `public contract`: a government, public-hospital, or public-university document, including fee schedules and board packets.
  - `forum anecdote`
  - `vendor case study / vendor blog`: vendor marketing, including "industry ranges" compiled by a vendor. These are biased; treat as soft.
  - `trade press`
  - `regulation`: Federal Register or CMS.
- **Verification level.** "Opened" means I fetched the page and read the figure. "Snippet" means the figure appeared in a search result's content but I could not open the page (blocked or not fetched). Snippet-only figures are marked **(snippet)**.
- **Sites that blocked fetching (HTTP 403):** capterra.com, softwareadvice.com, getapp.com, research.chop.edu, asprcmsolutions.com, yespress.io (the RES Systems profile). medwave.io returned 503. Figures from these sites are snippet-level only.
- **No Reddit threads surfaced** in any search, including `site:reddit.com` queries, so forum evidence comes from AAPC forums and Upwork postings only.
- Anything labeled **ESTIMATE** or **HYPOTHESIS** is our own reasoning, not sourced data.

---

## 1. Medicaid revalidation / enrollment maintenance (home care, ABA, behavioral health)

### What customers pay

| Vendor / type | Pricing model | Price / range | Source type | URL |
|---|---|---|---|---|
| CMS federal application fee (institutional providers: initial enrollment, **revalidation**, new practice location; Medicare, Medicaid, CHIP) | Government fee per application | **$750 for CY2026**. Individual physicians and non-physician practitioners are exempt. | regulation (opened) | https://www.govinfo.gov/content/pkg/FR-2025-12-03/html/2025-21877.htm |
| CMS application fee CY2027 | Government fee | **$776 for CY2027** (applies Jan 1 – Dec 31, 2027; FR public-inspection doc 2026-24000) | trade press (opened; AHCA/NCAL) | https://www.ahcancal.org/News-and-Communications/Blog/Pages/CMS-Increases-Provider-Enrollment-Application-Fee-to-$776-for-2027-.aspx |
| KS Credential Bridge | Per transaction + monthly | $75 per payer submission; **$200 per Medicaid enrollment** (MCOs $75 per payer); $65 per provider per payer re-credentialing; **$40/provider/month** "Ongoing Compliance Package" | public pricing page (opened) | https://website-kscredentialbridge-com.pages.dev/services |
| RCM Matter | Per application; monthly maintenance | $250–$300 per application (solo); $7,200+ new-practice pack (12 payers); **$199/provider/month** "Continuous Credentialing Care Plan," which includes recredentialing **and revalidation** | public pricing page (opened) | https://rcmmatter.com/credentialing-services |
| MBPros (Medical Billing Professionals) | Per payer, 50% deposit, balance on approval | $399.95 per payer; $199.95 for billing clients. Dated 2018. | public pricing page (opened, PDF) | https://mbpros.deskpro.com/news/posts/pdf/new-insurance-credentialing-service |
| MedSole RCM | Per payer, charged after submission/approval | $99 per payer application, revalidation/recredentialing included, no monthly fee | public pricing page / vendor blog (opened) | https://medsolercm.com/blog/credentialing-cost |
| MedSole "market survey" of 8 unnamed vendors | Per application; monthly; hourly | $100–$500 per payer application; $45–$60/provider/month maintenance (one example); $50–$100/hr consultant (unsourced) | vendor blog (opened; competitor-compiled, unnamed sources) | https://medsolercm.com/blog/credentialing-cost |
| MedSole, ABA-specific "industry" ranges | Per payer; Medicaid state enrollment | **$300–$600 per Medicaid state enrollment**; $200–$500 per payer (group + 1 provider); $100–$250 per RBT per payer; CAQH upkeep $50–$150/month | vendor blog (opened) | https://medsolercm.com/blog/aba-credentialing-services |
| Carepatron "typical industry ranges" | Per payer; package; monthly | $100–$300 per payer (initial); **$150–$250 per payer recredentialing**; $2,500–$5,000 full package per provider; **$100–$500/provider/month maintenance** | vendor blog (opened) | https://www.carepatron.com/blog/how-much-does-credentialing-cost |
| Medwave | Annual revalidation/recredentialing | $600–$2,400/yr per provider, depending on payer count | vendor blog **(snippet; site returned 503)** | https://medwave.io/2026/03/how-much-does-medical-credentialing-cost/ |
| Upwork client postings (credentialing / enrollment, including home health, behavioral health, ABA) | Hourly freelance | $7–$11/hr (ABA, CA); $8.50/hr (CAQH and enrollment); $10–$30/hr (6-state credentialing) | forum anecdote / marketplace **(snippet)** | https://www.upwork.com/freelance-jobs/apply/Insurance-Credentialing-Specialist-Needed-for-States_~022109822114924908606/ ; https://www.upwork.com/freelance-jobs/apply/Medical-Credentialing-Specialist-ABA-Therapy-Provider-California_~022068054777520259547/ |
| In-house staff (PayScale) | Salary | ~$19–$22/hr for a credentialing specialist with Medicaid-enrollment skills | review/salary site **(snippet)** | https://www.payscale.com/research/US/Job=Credentialing_Specialist/Hourly_Rate/e33834c6/Medicaid-Enrollment |
| Fiverr gigs (home care Medicaid/Medicare enrollment) | Per gig | $50–$100 (scope unclear) | marketplace **(snippet)** | https://fiverr.com/sandraa_smiitt/do-care-home-business-setup-credentialing-enrollment-and-licensing-application |

**State-level fee notes.** These were opened or seen in search results. Ohio, Kentucky, Massachusetts, Mississippi, and North Carolina all pass through the same federal $750 (2026) fee to *organizational* Medicaid providers. Providers that already paid Medicare or another state within the window are exempt (Minnesota cites a 5-year window). Sources (snippets): https://chfs.ky.gov/agencies/dms/provider/Pages/AppFee.aspx , https://www.dhs.state.mn.us/dhs16_160862 , https://medicaid.ms.gov/providers/provider-enrollment/

### What this implies for our pricing

The market prices enrollment work **per transaction ($75–$500 per payer, $200–$600 for a Medicaid state enrollment)** plus a **maintenance retainer ($40–$500 per provider per month, clustered around $100–$200)**. Revalidation is often *bundled into* the maintenance retainer (RCM Matter, MedSole) rather than priced separately. When it is priced separately, it costs about $65–$250 per payer.

For an agency (home care or ABA), the government fee ($750 in 2026, $776 in 2027) is a pass-through and often larger than the service fee. Our offer is therefore anchored against a cheap per-transaction market, and the real value is avoiding a **lapse** (lost billing), not the filing labor. Retainer pricing per *location/agency* (not per clinician) fits agencies better. Offshore and freelance labor at $7–$30/hr sets a low floor for pure form-filling, so we should sell monitoring plus guaranteed on-time filing, not data entry.

---

## 2. Underpayment recovery for small practices

### What customers pay

| Vendor / type | Pricing model | Price / range | Source type | URL |
|---|---|---|---|---|
| Underpayment-recovery vendors generally (MD Clarity, Cloudmed, Revecore, BESLER, Aspirion per article) | Contingency on recovered revenue | **"typically 20 to 35 percent" of recovered revenue** | vendor blog (opened; published by MD Clarity, a competitor in the list) | https://www.mdclarity.com/comparison/best-healthcare-underpayment-recovery-services |
| MD Clarity Revenue Recovery Services | Contingency | % not published ("compensated when you recover underpayments") | public pricing page (opened) | https://www.mdclarity.com/underpayment-recovery-services ; https://www.mdclarity.com/new-pricing |
| MD Clarity RevFind (software) | Subscription by monthly encounter volume | No public price ("priced based on monthly encounter volume", annual agreement) | public pricing page (opened) | https://www.mdclarity.com/new-pricing |
| MD Clarity PayerMonitor (contract AI tool) | Monthly per team | **$500/month Starter; $1,850/month Professional**; Enterprise custom | vendor blog (opened; MD Clarity's own comparison page) | https://www.mdclarity.com/comparison/docusign-clm-vs-md-clarity-payermonitor |
| DocuSign CLM (generic contract management, for reference) | Enterprise license | Est. $10,000–$50,000+/yr; ~$150/user/month for SMB (MD Clarity's estimate) | vendor blog (opened) | same as above |
| Rivet (contract mgmt + underpayment detection) | Subscription | **No public pricing found.** G2 says pricing is not provided. | review site **(snippet)** | https://www.g2.com/products/rivet-rivet/reviews |
| Clinical Speed (hospital-focused underpayment audit) | Contingency, no setup fee | % "set in the proposal"; not published | public pricing page (opened) | https://www.clinicalspeedaudits.com/ |
| CompuGroup Medical 90+ Aged AR program | Contingency ("paid only when client is paid") | % not published | public pricing page (opened) | https://www.cgm.com/usa_en/products/billing-services-edi/aria-rcm-services/90-aged-ar-program.html |
| Unnamed underpayment-audit vendor | Contingency | "30% of recovered funds only once they are reconciled" | vendor page **(snippet; could not identify or open the vendor page; treat as unverified)** | search result only, no verifiable URL |
| Tulare Local Health Care District / Genesa Reimbursement Group (Medicare bad-debt recovery, 2020) | Contingency | **18% contingency fee** (e.g., $36,000 on $200,000 recovered) | public contract (opened, PDF text extracted) | https://tularehealth.specialdistrict.org/files/e2b8b5820/Medicare+Bad+Debt+Recovery+Project+2020+01+22.pdf |
| Medicare Recovery Audit Contractors (government benchmark, overpayments not underpayments) | Contingency | 9.0%–12.5% (FY2009–10), base rate example 15% | regulation / CMS doc **(snippet)** | https://www.cms.gov/research-statistics-data-and-systems/monitoring-programs/medicare-ffs-compliance-programs/recovery-audit-program/downloads/rac-program-myths-12-18-12.pdf |
| Debt collection agencies (adjacent market) | Contingency | 25–45% of collected debt | vendor blog **(snippet)** | https://experityhealth.com/?p=9189 |
| Texas public-entity attorney contingency cap (adjacent) | Contingency | Capped at 35% | trade press (opened; Texas Hospital Association) | https://www.tha.org/blog/contingency-fee-agreements-may-be-the-right-prescription/ |
| **Full-service medical billing companies** (context: what practices already pay their biller) | % of collections | **4%–10% of collections; most small practices 5%–7%** | vendor blog (opened; Carepatron) | https://www.carepatron.com/blog/how-much-do-medical-billing-services-cost/ |
| Same, by specialty | % of collections | 4%–10% overall; 5%–8% typical small/mid; 8%–12% cardiology/ortho/oncology | vendor blog (opened; Sorso) | https://www.thesorso.com/answers/medical-billing-contingency-fee |
| Carepatron managed billing | Monthly + % | $79–$99/provider/month + 3.9% of collections + $0.25/claim | public pricing page (opened, via blog) | https://www.carepatron.com/blog/how-much-do-medical-billing-services-cost/ |
| MedSole RCM billing | % of collections | 2.99% | public pricing page (opened) | https://medsolercm.com/blog/credentialing-cost |
| Tulare Local Healthcare District / HRG patient billing agreement (2018) | % of collections | 3.0% inpatient, 4.0% outpatient, 7.5% self-pay | public contract (opened, PDF text extracted) | https://TulareLocalHealthcareDistrict.org/files/10faa7c38/6+HRG+Patient+Billing+Services+Agreement.pdf |
| AAPC forum (2015) | % of collections | "6–10%"; "7% of collections"; ~3% for simple specialties | forum anecdote (opened) | https://www.aapc.com/discuss/threads/medical-billing-services-question.127193 |
| HelpSquad (offshore billing seat) | Weekly / hourly | ~$399/week per dedicated seat; from $8/hour | public pricing page (opened) | https://helpsquad.com/blog/beyond-denials-how-outsourced-payer-underpayment-recovery-finds-revenue-your-denial-reports-miss/ |

**Size of the prize (vendor claims, not prices):** Steady Medical Billing claims "$42,000 in recoveries per provider" and "18–22%" recovered (opened; no methodology): https://steadymedicalbilling.com/services/medical-underpayment-recovery-services/ . Rivet claims 2.5–3% of billed line items are underpaid (snippet): https://www.rivethealth.com/blog/underpaid-claims . MGMA: 48% of practice leaders audit payer payments monthly (30%) or quarterly (18%) (snippet): https://www.mgma.com/mgma-stat/regular-auditing-of-payer-payments-crucial-to-ensure-accurate-reimbursement

### What this implies for our pricing

Contingency is the dominant model for *recovery*. The only published range is **20–35%** (a vendor-compiled range). Verifiable public anchors sit at **18%** (a public hospital district's bad-debt recovery) and 9–15% (Medicare RACs, a government-scale benchmark). I found **no public contingency rate from a vendor that targets small physician practices.** Most small-practice vendors hide the rate.

Practices already pay their biller 4–10% of *all* collections. A 20–30% cut of *incremental* found money is therefore psychologically easy ("free money"), but it can trigger "why isn't my biller catching this?" friction. Software-only options (about $500–$1,850/month) are priced for groups or RCM teams and are too expensive for a solo practice. That gap supports a contingency-first offer for small practices.

---

## 3. Nursing homes: Medicaid-pending / LTC Medicaid application processing

### What customers pay

| Vendor / type | Pricing model | Price / range | Source type | URL |
|---|---|---|---|---|
| Palmetto Medicaid Eligibility Consulting (SC) | Flat fee per application, 3 tiers; recert fee | **$2,500 / $4,500 (+$400 if transfer/promissory note) / $4,900**; annual recertification **$600** ($300 + $300). "Usually paid from the applicant's assets." | public pricing page (opened) | https://www.palmettomec.com/copy-of-about-us |
| Senior Care Resources (FL, all 67 counties) | Flat fee per application | **$3,500** from screening through approval; legal work quoted separately | public pricing page (opened) | https://seniorcareres.com/florida-medicaid-planning |
| Navigaid (platform for SNFs) | Platform: quote; application services "at no cost to your facility" | Platform price not public. Full Medicaid Application Services free to the facility (payer not stated). Claims 99% approval, 100,000+ applications. | public pricing page (opened) | https://www.mynavigaid.com/skilled-nursing-facilities |
| RES Systems (facility-side eligibility) | **Contingency, "agreed case by case," collected only after payment arrives** | % not published | vendor profile **(snippet; page returned 403)** | https://yespress.io/res |
| Panacea Healthcare Solutions (hospital/facility Medicaid eligibility outsourcing) | Not stated | **No public pricing found** (flyer text extracted; no fees) | vendor brochure (opened) | https://www.panaceainc.com/wp-content/uploads/2025/11/Panacea-Medicaid-Eligbiliity-Program-Final-1.pdf |
| Precision Medicaid (FL, nursing-home applications) | Agreement "cancellable at any time" | **No public pricing found** | vendor page (opened) | https://www.dhclaw.com/reports/precision-medicaid.cfm |
| Elder law attorneys: aggregator ranges | Flat or hourly | Hourly **$300–$600/hr**; basic application help **$500–$3,000+**; full planning $3,000–$15,000; crisis planning $5,000–$15,000+; appeal $1,500–$10,000+ | trade press / aggregator (opened; ThePricer, unsourced) | https://www.thepricer.org/how-much-does-a-medicaid-lawyer-cost/ |
| ElderLawAnswers (attorney author, 2013) | Flat fee | "fees in the $10,000 range" (author's guess, planning + application) | trade press (opened; dated) | https://www.elderlawanswers.com/how-much-will-medicaid-planning-and-application-cost-12408 |
| Elder law attorney blog | Flat fee | "about one-half the cost of one month of long-term care" | vendor blog **(snippet)** | https://www.eldercarelawyer.com/blog/the-devil-can-be-in-the-details/ |
| AgingCare commenter | Attorney flat fee | $6,000 for a Medicaid application (paid from resident's assets as spend-down) | forum anecdote **(snippet)** | https://www.agingcare.com/Articles/comments/175997?page=1 |
| Medicaid planning firm (pricing page) | Per item | $1,500 appeal fee; application-prep fee "applied separately" (amount not shown) | public pricing page **(snippet; page now 404)** | https://silver-lining-solutions.squarespace.com/pricing |
| **Facility-paid outsourced Medicaid-pending processing (B2B)** | n/a | **No public pricing found.** I found no public contract, county nursing home RFP, or vendor rate card showing what an SNF pays per application. | n/a | (searches of county/hospital-district board packets returned nothing relevant) |

**Context on facility exposure (not prices).** A vendor blog cites AHCA data that SNFs carried **$20,000–$30,000 in AR per Medicaid-pending resident** (2022). This is unverified; I could not locate the AHCA source (snippet): https://sparkco.ai/blog/medicaid-pending-applications-guide-for-skilled-nursing-facilities . If an applicant is denied, the facility "in most cases … will simply not be paid" (snippet): https://www.medicaidplanningassistance.org/medicaid-pending.md

### What this implies for our pricing

There are two distinct markets. (a) **Family-paid** application help is well priced in public: **$2,500–$4,900 flat** from non-attorney firms, and **$500–$15,000** from attorneys depending on planning complexity. It is often paid from the applicant's assets as a spend-down. (b) **Facility-paid** outsourcing, which is our B2B target, is **opaque**. Vendors either hide price (contingency "case by case") or claim to be free to the facility, presumably monetized another way; the payer is not stated.

This means we cannot benchmark B2B price from public data. It must come from customer interviews. The facility's economic stake per pending resident (tens of thousands in AR, unverified) suggests a per-approved-application fee in the low thousands would be justifiable. The family-paid market shows that $2,500–$3,500 per application is an accepted price point for the full job.

---

## 4. MIPS quality reporting for solo / small practices

### What customers pay

| Vendor / type | Pricing model | Price / range | Source type | URL |
|---|---|---|---|---|
| MDinteractive (qualified registry) | Per clinician per year, by # categories | **$389 (1 category) / $439 (2) / $499 (3)**; QRDA I generation $250/NPI/yr | public pricing page (opened) | https://mdinteractive.com/services-and-pricing |
| Healthmonix Prism (MIPSpro) | Per provider per year + implementation | **$389/provider/yr** + **$300 implementation fee** on first license; IA/PI/Cost as add-ons; consulting quote-only | public pricing page (opened) | https://healthmonix.com/?p=43172 |
| Healthmonix older MIPSpro tiers | Per provider per year | $389 / $439 / $499 / $699 (Basic → Enterprise) | public pricing page **(snippet; older page)** | https://healthmonix.com/?p=24026 |
| ReportingMD Essentials (2027) | Per provider per year; min. 3 providers | **$349 (Quality only); $449 (Quality + PI + IA)**; Enterprise full service quote-only. **Solo practices not eligible.** | public pricing page (opened) | https://www.reportingmd.com/post/reportingmd-mips-services-and-pricing-enterprise-and-essentials-2027 |
| Mingle Health | Per provider subscription | **$49/provider/month billed annually (~$588/yr)** + data processing fee; includes a dedicated consultant | public pricing page (opened) | https://minglehealth.com/products-services/mips-solutions/mips-qualified-registry-pricing/ |
| ACR (radiology QCDR) | Per physician per year | **$299 members / $1,399 non-members**; $650 non-radiologist physician; on top of NRDR fees (page modified Sept 2026) | public pricing page (opened) | https://acrsupport.acr.org/support/solutions/articles/11000032100-mips-reporting-fees |
| Health Catalyst MeasureAble | Per clinician per year | "Starting at $199" (includes submission) | vendor press release **(snippet)** | https://www.healthcatalyst.com/news/health-catalysts-measureable-earns-onc-health-it-certification |
| Reg-ent (AAO-HNS ENT registry) | One-time + subscription | $250 one-time per provider + annual subscription by practice size | public pricing page **(snippet)** | https://landing.entnet.org/reg-ent-for-quality-mips-reporting |
| Primewell Med Solutions (full-service) | Per provider | **$2,500/provider upfront or $3,500/provider split**, dedicated consultant | public pricing page (opened) | https://primewellmedsolutions.com/mips-services/ |
| Industry guide ranges | Per clinician per year | Registry submission **$200–$600**; full MIPS management **$1,500–$4,000** | vendor blog (opened; GoMedicalBilling) | https://www.gomedicalbilling.com/blog/mips-reporting-2026-survival-guide |
| Total internal cost of MIPS participation (2019 data) | Staff time | **$12,811 per physician/yr**, 200+ staff hours per physician (JAMA Health Forum study) | trade press (opened; HFMA) | https://www.hfma.org/payment-reimbursement-and-managed-care/macra/study-quantifies-the-cost-to-physician-practices-of-participat |
| Same, restated in 2026 | Staff time | ~200 hours; ~$13,000 per physician/yr | trade press (opened; Medical Economics, Oct 16 2026) | https://www.medicaleconomics.com/view/medicare-s-mips-program-10-years-200-hours-a-year-and-a-1-tip |
| EHR-integrated MIPS add-ons | Varies | **No public pricing found** (guide says they "vary in price"; ModMed and CureMD advising pages show no price) | n/a | https://modmed.com/services/mips-advising/ ; https://curemd.com/mips-consulting-services |

**Policy note affecting demand.** The CY2027 PFS final rule fact sheet says CMS will **sunset traditional MIPS after the CY2030 performance period** (modified from the proposed post-2028 sunset). After that, MIPS Value Pathways (MVPs) become the only MIPS reporting option for those not in Advanced APMs. Source: CMS 2027 QPP final rule fact sheet (opened, PDF text extracted): https://www.ama-assn.org/system/files/2027-qpp-final-rule-fact-sheet.pdf

### What this implies for our pricing

MIPS is the **most transparent and most commoditized** of the five jobs. Self-serve registry submission clusters tightly at **$199–$499 per clinician per year** (about $590/yr for Mingle with a consultant included). Done-for-you service runs **$1,500–$4,000 per clinician per year**. Some vendors exclude solo practices (ReportingMD's 3-provider minimum), which leaves a gap.

Against a ~$13k/physician internal burden, there is room above registry pricing for a done-for-you service. However, the ceiling is set by visible competitors and the program is being restructured (MVP-only after 2030). That creates a transition-consulting moment but also churn risk.

---

## 5. Clinical research sites: invoicing and sponsor receivables recovery

### What customers pay

| Vendor / type | Pricing model | Price / range | Source type | URL |
|---|---|---|---|---|
| CRIO (site CTMS/eSource) | Flat monthly (directory listing) | "Starting at $200/month" per Capterra, Software Advice, GetApp. Enterprise DNA says CRIO publishes no prices and quotes after a demo. | review site **(snippet; Capterra/SA/GetApp returned 403)** | https://www.capterra.com/p/166083/Clinical-Research-IO/ ; https://enterprisedna.co/omni/instead-of/crio/pricing |
| RealTime CTMS (eClinical Solutions) | Monthly | Starting **$195/mo** (Software Advice), **$295/mo** (SourceForge), **500/mo** (GetApp). G2 says "Contact Us" (data from 2024). | review site **(snippet; blocked)** | https://www.softwareadvice.com/clinical-trial-management/realtime-ctms-profile ; https://sourceforge.net/software/product/RealTime-CTMS/ ; https://www.getapp.com/clinical-trial-management-software/a/realtime-ctms |
| Advarra OnCore / Clinical Conductor | Annual subscription by modules and protocol volume | **No public pricing found** (quote-based) | public pricing page **(snippet)** | https://advarra.com/?p=45523 |
| Florence eBinders (eRegulatory) | Per study / per active study site | No public price. Florence says **sponsors reimburse sites per trial**. AWS Marketplace meters "Active Study Site." | public FAQ / marketplace **(snippet)** | https://florencehc.com/faq-items/florence ; https://aws.amazon.com/marketplace/pp/prodview-rey2735v4sotc |
| University of Utah (internal CTMS/OnCore fee to industry studies) | Per study start-up + annual | **$4,000 start-up + $2,000/yr** (industry); $2,500 + $1,500 (federal/foundation) | public contract / fee schedule (opened) | https://ctsi.utah.edu/crso/oncore/oncore-faq |
| Medical College of Wisconsin (CTMS fee) | Per industry study | **$2,065** incl. initial calendar build (from 7/1/2023) | public fee schedule (opened) | https://www.mcw.edu/departments/research-systems/oncore/oncore-support |
| UCLA coverage analysis and financial activation | Per study + per amendment | **$2,950 per industry study; $1,250 per amendment** (effective 3/1/25) | public fee schedule (opened, PDF text extracted) | https://www.researchgo.ucla.edu/printpdf/204 |
| UCHealth (CO) Medicare coverage analysis | Per study + amendment | $1,700 initial; $600 per amendment (from Feb 2022) | public fee schedule **(snippet)** | https://research.cuanschutz.edu/crs/clinical-research-support/clinical-research-administration/updates/newsletter/uchealth-medicare-coverage-analysis-fee-effective-february-1-2022 |
| Loyola University Medical Center | Per study + amendment | $3,000 initial coverage analysis; $500 amendment (2018 schedule) | public fee schedule **(snippet)** | https://luc.edu/media/lucedu/hscresearchservices/internaldocuments/revenue-integrity-fee-schedule.pdf |
| University of Virginia CTU (budgeting and **sponsor invoicing** fee-for-service) | **Hourly**, time tracked in OnCore, PI invoiced monthly | Rate not shown on page (separate fee page) | public fee schedule (opened) | https://med.virginia.edu/clinicalresearch/clinical-trials-unit/clinical-trials-billing-and-finance |
| WCG, Advarra (site budget development/negotiation services) | Not stated | **No public pricing found** | vendor pages (opened/snippet) | https://www.wcgclinical.com/solutions/budget-development-negotiation/ |
| Outsourced site invoicing / sponsor-AR recovery services for independent sites | n/a | **No public pricing found.** No vendor rate card, contingency %, or public contract located. The Diligent Pharma 2026 vendor roundup lists vendors but no prices. | n/a | https://www.diligentpharma.com/resources/clinical-trial-budget-site-payment-vendors-2026 |

**Context on the size of the problem (not prices).**
- WCG/PharmaSeek: independent sites fail to collect about **$3,500 per study** on average; 15% of the loss is due to inadequate invoicing (vendor PDF, snippet): https://www.wcgclinical.com/wp-content/uploads/2022/03/10-tips-to-help-research-sites-recognize-earned-revenue.pdf
- 2023 SCRS survey: **23% of sites** reported that **31–40% of their invoices were more than 90 days past due**. Holdbacks are typically ~10% of earned revenue (opened; IntuitionLabs summary): https://intuitionlabs.ai/articles/clinical-trial-site-payment-benchmarks

### What this implies for our pricing

Software is cheap and visible at the low end (directory listings of about **$195–$500 per month** for site CTMS). Academic centers charge **$2,000–$4,000 per study** internally for CTMS/financial setup and **about $1,700–$3,000 per study** for coverage analysis; these are built into sponsor budgets.

There is **no public price for outsourced invoicing or receivables recovery** at independent sites. That is both a risk (unvalidated willingness to pay) and an opening (no anchor to undercut). Because uninvoiced work is "found money" much like underpayments, a contingency model on recovered or newly invoiced amounts is the natural analog. However, sites already budget fixed per-study admin fees, so a per-active-study subscription is also plausible.

---

## Summary table

| Job | Typical current spend (sourced range) | Dominant model | Confidence |
|---|---|---|---|
| 1. Medicaid revalidation / enrollment maintenance | $75–$600 per enrollment/application (Medicaid state enrollment ~$200–$600); $40–$500/provider/mo maintenance (cluster $100–$200); $750 (2026) / $776 (2027) federal fee for institutional providers (pass-through) | Per application + monthly maintenance retainer; revalidation often bundled | **Medium-high** (several public pricing pages + Federal Register) |
| 2. Underpayment recovery (small practices) | Contingency **20–35%** (vendor-compiled); 18% in one public bad-debt contract; RAC benchmark 9–15%. Software $500–$1,850/mo. Billing cos. 4–10% of all collections. | Contingency on recovered $ | **Medium-low** for contingency % (no small-practice vendor publishes a rate); high for billing-company % |
| 3. Medicaid-pending / LTC application processing | Family-paid: $2,500–$4,900 flat per application, $600 recert; attorneys $500–$15,000, $300–$600/hr. **Facility-paid: no public pricing found.** | Flat fee per application (family side); contingency / "free to facility" (B2B side, opaque) | **Low** for B2B; medium for family-paid |
| 4. MIPS reporting (solo/small) | Registry $199–$590/clinician/yr; full service $1,500–$4,000/clinician/yr; internal burden ~$12.8k–$13k/physician/yr | Per clinician per year subscription | **High** (many public pricing pages) |
| 5. Clinical research site invoicing / AR recovery | CTMS ~$195–$500/mo (directory snippets); academic internal fees $2,000–$4,000/study + $1,700–$3,000 coverage analysis. **Outsourced invoicing/AR recovery: no public pricing found.** | Software subscription; per-study fees; services opaque | **Low** |

## Starting price hypotheses (HYPOTHESES, not sourced data)

These are our proposed opening prices for discovery calls and pilots. Each is reasoned from the ranges above and still needs testing with customers.

1. **Medicaid revalidation / enrollment maintenance.** *HYPOTHESIS:* **$149 per agency location per month** for monitoring, deadline tracking, and document vault, **plus $350 per revalidation or Medicaid enrollment filed**, with the CMS/state fee passed through at cost. Offer a "no lapse" guarantee (refund the year if we miss a deadline). Rationale: this sits inside the $40–$500/mo retainer band and the $200–$600 Medicaid enrollment band. Pricing per location rather than per clinician fits agencies.
2. **Underpayment recovery.** *HYPOTHESIS:* **free initial audit (last 12 months of ERAs), then 20% contingency on recovered dollars**, with no minimum. After that, optionally **$99–$199/provider/month** for ongoing monitoring with a lower 10% contingency. Rationale: this undercuts the 20–35% vendor range and sits near the 18% public anchor. It is still well above the 4–10% billing-company fee, so the margin is there if AI keeps cost per finding low.
3. **Medicaid-pending (nursing homes).** *HYPOTHESIS:* **$1,500 per application, billed 50% on submission and 50% on approval** (or about $2,000 on approval only), plus **$300 per annual recertification**, paid by the facility. Rationale: this is below the $2,500–$4,900 family-paid price, and a facility-paid fee avoids the conflict-of-interest issues of charging families. **Lowest-confidence hypothesis**: there is no B2B public anchor, so validate it in the first five facility interviews.
4. **MIPS reporting.** *HYPOTHESIS:* **$399 per clinician per year self-serve, or $1,200 per clinician per year done-for-you** (including MVP selection and the post-2030 transition plan), with **no minimum provider count** so solo practices are welcome. Rationale: this matches the registry midpoint and is below the $1,500–$4,000 full-service band. It targets solos that ReportingMD excludes. Note the tight ceiling and the policy churn.
5. **Clinical research site invoicing / AR recovery.** *HYPOTHESIS:* **15% contingency on recovered past-due or never-invoiced sponsor receivables** for the initial backlog clean-up, then **$75 per active study per month** (or about $500/month per site minimum) for ongoing invoice generation and follow-up. Rationale: there is no public anchor. Per-study pricing mirrors how academic centers charge ($2,000–$4,000 per study) and how sponsors reimburse eRegulatory per trial. The contingency piece mirrors the underpayment logic.

## Gaps and suggested follow-ups

- Get 3–5 actual quotes (mystery-shop) from small-practice underpayment vendors to replace the vendor-compiled 20–35% range.
- Find a facility-paid Medicaid-pending contract. Try state Medicaid-agency procurement portals and county-owned nursing home board minutes in NY, PA, WI, and MN, where many nursing homes are county-owned. Otherwise ask in interviews.
- Look for a public contract for clinical-site finance outsourcing (e.g., a public university health system contracting out research billing), or ask SCRS members.
- Capterra, Software Advice, and GetApp blocked automated fetching. A manual check of the CRIO and RealTime listings would firm up the CTMS figures.

---
**Cross-check (2026-12-09, separate search):** Two key facts checked again. (1) The $776 CY2027 institutional application fee matches the Federal Register public-inspection notice 2026-24000 (https://public-inspection.federalregister.gov/2026-24000.pdf) and NC Medicaid (https://medicaid.ncdhhs.gov/blog/2026/12/02/federal-provider-enrollment-application-fee-increase-year-2027). (2) Traditional MIPS sunset: HFMA's and HIT Consultant's final-rule summaries say traditional MIPS ends starting with the **CY2031** performance period, so CY2030 is the last traditional year. That matches the text above (https://www.hfma.org/payment-reimbursement-and-managed-care/cy-2027-pfs-final-rule-summary-part-iii-quality-payment-program/).
