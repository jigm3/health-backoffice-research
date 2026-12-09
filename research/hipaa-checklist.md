# HIPAA checklist for a 2-person business associate startup

*What must be in place before we touch patient data (PHI).*

**Research date:** 2026-12-09
**Who this is for:** two founders building a B2B healthcare back-office service. We will handle claims and remittance data (837/835), Medicaid enrollment and revalidation documents, and possibly resident Medicaid applications for facilities.

> **Not legal advice.** This is a research summary written by non-lawyers to organize our own work. HIPAA, state privacy law and contract terms depend on facts. **Before we sign our first BAA or receive real PHI, a healthcare attorney should review our BAA template, our role analysis (Section 1) and our policies.** Anything marked **Unverified** could not be confirmed against a primary source and needs checking.

**How sources were checked.**
- **Regulation text** was pulled directly from the eCFR API (Title 45, current as of 2026-12-07).
- **Federal Register documents** were opened on govinfo.gov or through the federalregister.gov API.
- **hhs.gov pages** returned "403 Access Denied" to automated fetches. For those, the URL and the quoted content come from search-result snippets that matched the page, and they are marked "(HHS page, via search snippet)". We did not read the full pages.
- **Vendor pages** were opened directly unless noted otherwise.

---

## 0. Status of HIPAA rule changes (as of 2026-12-09)

| Item | Status | What it means for us |
|---|---|---|
| **HIPAA Security Rule update** ("HIPAA Security Rule To Strengthen the Cybersecurity of ePHI", RIN 0945-AA22) | **Still only PROPOSED. Not final.** The NPRM was published 2025-01-06 (90 FR 898) and comments closed 2025-03-07. A federalregister.gov API search for "HIPAA Security Rule" documents since 2025-01-01 returned no final rule; the only Security Rule document is the 2025 proposed rule. The latest Unified Agenda entry on reginfo.gov lists the stage as **"Long-Term Actions"** with **"Final Action 07/00/2027"**. The Spring 2025 agenda had targeted 05/2026. | The **current** Security Rule (2003, as amended 2013) is the law. The proposed items (mandatory MFA and encryption, asset inventory and network map, 72-hour restoration, annual compliance audit, vulnerability scans every 6 months, annual BA verification) are **not legally required yet**. They are a clear signal of OCR's expectations, though, and sophisticated customers already ask for most of them. **Build to the proposed rule anyway** (Section 3). |
| **HIPAA Privacy Rule changes** ("Changes To Support Coordinated Care and Individual Engagement and Reduce Regulatory Burdens") | **FINAL.** Published 2026-11-19 (91 FR 74848, FR Doc. 2026-23429). **Effective 2027-01-19; compliance generally by 2027-07-19.** *(Cross-check note: several law-firm summaries give 2027-01-18 / 2027-07-17 instead (60 + 180 days from publication). Confirm against the Federal Register text. Either way, plan for mid-July 2027.)* | Mostly affects covered entities, but two points touch BAs. (1) If a BA handles patient access requests for a customer, it must respond within **15 calendar days** from the compliance date. (2) Existing compliant BAAs get a transition period of up to 1 year after the effective date. |
| **2024 reproductive health privacy rule** | **Vacated.** *Purl v. HHS* (N.D. Tex., Judge Kacsmaryk, June 2025) vacated almost all of it. Intervenors' appeal to the Fifth Circuit was voluntarily dismissed on 2025-09-10. The only surviving piece is the Notice of Privacy Practices change tied to 42 CFR Part 2. | No action for us as a BA. The long-standing Privacy Rule limits still apply. |
| **Civil money penalty amounts** | The **2025 inflation-adjusted amounts** are in force, published 2026-01-28 (91 FR 3665). HHS announced **no 2026 adjustment** (FR Doc. 2026-21524) because OMB cancelled it (M-26-11) after the shutdown delayed October 2025 CPI data. | See Section 6 for the figures. |

**Sources:**
- Security NPRM: https://www.federalregister.gov/documents/2025/01/06/2024-30983/hipaa-security-rule-to-strengthen-the-cybersecurity-of-electronic-protected-health-information (full text read at https://www.govinfo.gov/content/pkg/FR-2025-01-06/html/2024-30983.htm)
- Unified Agenda entry: https://www.reginfo.gov/public/do/eAgendaViewRule?pubId=202510&RIN=0945-AA22 (opened; the page shows "Publication ID: 2026"). Spring 2025 edition: https://www.reginfo.gov/public/do/eAgendaViewRule?pubId=202504&RIN=0945-AA22
- HHS NPRM overview page (HHS page, not fetched): https://www.hhs.gov/hipaa/for-professionals/security/hipaa-security-rule-nprm/index.html
- Secondary confirmation that it is not finalized and is now targeted for July 2027: HIPAA Journal, "HIPAA Updates and HIPAA Changes in 2026" (posted 2026-11-17), https://www.hipaajournal.com/hipaa-updates-hipaa-changes/
- 2026 Privacy final rule: https://www.federalregister.gov/documents/2026/11/19/2026-23429/hipaa-privacy-rule-changes-to-support-coordinated-care-and-individual-engagement-and-reduce (full text read at https://www.govinfo.gov/content/pkg/FR-2026-11-19/html/2026-23429.htm). HHS page (via search snippet): https://www.hhs.gov/hipaa/for-professionals/privacy/2026-privacy-final-rule/index.html
- Reproductive health rule: UNC School of Government, "Final Update on the 2024 HIPAA Final Rule Regarding Reproductive Health" (Sept 2025), https://canons.sog.unc.edu/2025/09/final-update-2024-hipaa-final-rule/ ; Holland & Knight (June 20, 2025), https://www.hklaw.com/en/insights/publications/2025/06/hipaas-reproductive-health-rule-is-vacated-nationally

---

## 1. Are we a business associate?

**Almost certainly yes, for the claims and remittance work.** Under 45 CFR 160.103, a **business associate** is a person who, on behalf of a covered entity (a provider, health plan or clearinghouse) and not as a member of its workforce, "creates, receives, maintains, or transmits protected health information for a function or activity regulated by this subchapter, **including claims processing or administration, data analysis, processing or administration, ... billing, benefit management, practice management, and repricing**." Providing "consulting, data aggregation, management, administrative ... or financial services" that involve PHI also counts.

- **Subcontractors are BAs too.** A "subcontractor that creates, receives, maintains, or transmits PHI on behalf of the business associate" is itself a business associate (160.103, paragraph (3)(iii)). This applies to our cloud host, email provider and LLM API vendor. It also means **we** are a subcontractor-BA if we work for a billing company rather than directly for the provider.
- **Medicaid enrollment and revalidation documents** for a provider (licenses, NPI and ownership data) are mostly provider business data, not PHI. They can still contain PHI, for example patient rosters or sample claims. Treat the workflow as in scope if any patient data can flow through it.
- **Resident Medicaid applications** (for example, for a nursing facility's residents) contain diagnoses, SSNs and financial data. If we do this **on behalf of the facility**, we are its BA. If we are engaged **directly by the resident or family**, HIPAA's BA rules may not apply to us for that work, but state privacy and breach laws still do. **This needs counsel review** (see Section 8).
- **Workforce:** both founders, plus any contractor or intern under our direct control, are "workforce" (160.103). They need training and access rules.

**BAs are directly liable under HIPAA, not just under contract.** Since HITECH and the 2013 Omnibus Rule, the Security Rule applies to BAs directly. 164.308, 164.312 and 164.316 all begin "A covered entity **or business associate** must...". The Breach Notification Rule (164.410) and parts of the Privacy Rule (164.502(a)(3), (e)) also apply directly. HHS OCR published a fact sheet listing the provisions under which BAs are directly liable (May 2019). Its examples include failing to comply with the Security Rule, failing to notify the covered entity of a breach, impermissible uses and disclosures, and failing to sign BAAs with subcontractors.

**Sources:**
- 45 CFR 160.103 (BA, subcontractor and workforce definitions): https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-160/subpart-A/section-160.103
- HHS, "Direct Liability of Business Associates" fact sheet (HHS page, via search snippet; contents also summarized by Jones Day, https://www.jonesday.com/HHS-Releases-Guidance-on-Direct-Liability-for-Business-Associates-Under-HIPAA-06-19-2019/): https://www.hhs.gov/hipaa/for-professionals/privacy/guidance/business-associates/factsheet/index.html
- HHS Business Associates guidance (HHS page): https://www.hhs.gov/hipaa/for-professionals/privacy/guidance/business-associates/index.html

---

## 2. Business Associate Agreements (BAAs)

### 2a. With each customer (covered entity, or the BA above us)

**No PHI changes hands until a signed BAA exists** (164.502(e), 164.308(b)). Under **45 CFR 164.504(e)(2)**, the BAA must:

1. **Establish the permitted and required uses and disclosures** of PHI. It may also permit (a) uses for our own "proper management and administration" and legal responsibilities, and (b) data aggregation for the customer's health care operations.
2. Require us to:
   - (A) not use or disclose PHI other than as the contract permits or as required by law;
   - (B) use appropriate safeguards and **comply with the Security Rule (Subpart C) for ePHI**;
   - (C) **report** any use or disclosure not allowed by the contract, **including breaches of unsecured PHI** under 164.410. 164.314(a)(2)(i)(C) adds that we must report **any security incident**;
   - (D) **flow the same restrictions down to subcontractors** under 164.502(e)(1)(ii);
   - (E)–(G) make PHI available for patient **access** (164.524), **amendment** (164.526) and **accounting of disclosures** (164.528);
   - (H) comply with the Privacy Rule when carrying out a covered entity's obligation on its behalf;
   - (I) make our books and records available to **HHS**;
   - (J) at termination, **return or destroy** PHI if feasible, or extend protections to anything we keep.
3. Let the covered entity **terminate** the contract if we violate a material term.

**What the BAA should say about AI and de-identification.** Under 164.502(a)(3), a BA may use PHI **only** as its BAA permits. If we want to (a) create **de-identified** data from customer PHI, or (b) use data to improve our models or services, the BAA must say so explicitly. Without that language, assume it is not allowed. *(HHS's de-identification guidance discusses BAs de-identifying data, but we did not read the full text: **Unverified wording**.)*

**HHS sample BAA provisions** were published January 25, 2013. HHS describes them as optional sample language, not sufficient for state law, and no substitute for a lawyer (HHS page, via search snippet): https://www.hhs.gov/hipaa/for-professionals/covered-entities/sample-business-associate-agreement-provisions/index.html

**Practical notes:**
- Large customers will send their own BAA ("paper"). Read it for terms beyond HIPAA's minimum: short breach-notice windows (for example 24 to 72 hours instead of HIPAA's 60 days), uncapped indemnities, cyber-insurance minimums, audit rights and offshore-data bans. These are commercial terms; negotiate them with counsel.
- **Upcoming change:** the 2026 Privacy final rule gives existing compliant BAAs up to **1 year after 2027-01-19** to be updated. A BA that handles access requests must meet the **15-calendar-day** deadline from the 2027-07-19 compliance date even if its BAA hasn't been amended (91 FR 74848, section IV.J). New BAAs we sign now should be drafted with the 2027 rule in mind.

### 2b. With every vendor that touches PHI (subcontractor BAAs)

Under 164.502(e)(1)(ii), 164.308(b)(2) and 164.314(a)(2)(iii), we may only let a subcontractor create, receive, maintain or transmit PHI on our behalf if we have **written satisfactory assurances**, which means a BAA meeting the same requirements. Typical vendors in scope: cloud hosting, database, object storage, email, file sharing, e-fax, e-signature (if documents contain PHI), video calls (if PHI is shown), LLM and AI APIs, OCR, logging and monitoring (if logs contain PHI), backup, ticketing/CRM (if PHI goes in), and contractors.

HHS cloud guidance (October 2016) says a cloud service provider that stores ePHI is a BA **even if the data is encrypted and the provider has no key** ("no-view services"). Storing PHI only encrypted does not remove the need for a BAA. A provider that receives only properly de-identified data is not a BA. (HHS pages, via search snippets: https://www.hhs.gov/hipaa/for-professionals/special-topics/health-information-technology/cloud-computing/index.html and FAQ https://www.hhs.gov/hipaa/for-professionals/faq/2076/if-a-csp-stores-only-encrypted-ephi-and-does-not-have-a-decryption-key-is-it-a-hipaa-business-associate/index.html)

**Sources:**
- 45 CFR 164.504(e): https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-164/subpart-E/section-164.504
- 45 CFR 164.502(a)(3), (e): https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-164/subpart-E/section-164.502
- 45 CFR 164.314: https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-164/subpart-C/section-164.314

---

## 3. Security Rule: what we must have (current law), plus what's coming

**How "addressable" works.** Each implementation specification is either **Required** or **Addressable**. For an addressable one, we must assess whether it is reasonable and appropriate, then either implement it, or **document why not and implement an equivalent alternative** (164.306(d)(3)). "Addressable" never means "optional". The 2025 NPRM would remove the distinction entirely.

| # | Requirement | Current rule (cite) | Proposed 2025 NPRM (not final) | What we do (2-person version) |
|---|---|---|---|---|
| 1 | **Risk analysis** | **Required.** "Accurate and thorough assessment of the potential risks and vulnerabilities to the confidentiality, integrity, and availability of ePHI" (164.308(a)(1)(ii)(A)) | Written, more prescriptive, reviewed at least every 12 months, tied to an asset inventory | Do a written risk analysis **before first PHI**. Use the free **HHS/ONC SRA Tool v3.7** (Windows app or Excel workbook; for small and medium practices; HealthIT.gov page last updated 2026-09-18). HHS says the tool also helps BAs. Map controls with **NIST SP 800-66r2**. Redo it yearly and whenever we add a system. |
| 2 | **Risk management** | **Required.** Reduce risks "to a reasonable and appropriate level" (164.308(a)(1)(ii)(B)) | Written risk management plan | A prioritized remediation list with owners and dates, kept with the risk analysis. |
| 3 | **Sanction policy; information system activity review** | **Required** (164.308(a)(1)(ii)(C), (D)) | — | One-page sanction policy. A monthly log review, documented. |
| 4 | **Security official** | **Required.** "Identify the security official" (164.308(a)(2)) | — | Founder A is Security Official, in writing. |
| 5 | **Privacy official** | 164.530(a) requires **covered entities** to designate a privacy official. The text does not impose this on BAs. | — | Name Founder B **Privacy Officer** anyway. Customers' BAAs and questionnaires expect one, and someone must own use/disclosure decisions, minimum necessary and patient-access requests. *(Best practice, not a strict BA requirement.)* |
| 6 | **Workforce security and access management** | Standards required; some specifications addressable (164.308(a)(3)–(4)) | Access removal within 1 hour of termination; notify other entities within 24 hours | Role-based access, least privilege, written access approvals, offboarding checklist. |
| 7 | **Security awareness training** | **Required standard** "for all members of its workforce (including management)" (164.308(a)(5)) | At least every 12 months | Train both founders before first PHI and yearly after that, with attendance records. HHS 405(d) "5 Threats" materials are free. Texas may require more (Section 8). |
| 8 | **Security incident procedures** | **Required:** identify, respond, mitigate, document (164.308(a)(6)) | Written incident response plan, tested | A 1–2 page incident response plan: who decides, the 4-factor breach assessment (Section 5), the customer-notice clock, and contact list (customers, counsel, insurer). |
| 9 | **Contingency plan** | Data backup, disaster recovery and emergency-mode plans are **Required**. Testing and criticality analysis are addressable (164.308(a)(7)) | **Restore critical systems and data within 72 hours** | Automated, encrypted, versioned backups in a BAA-covered service. Do a documented restore test before go-live and at least yearly. |
| 10 | **Periodic evaluation** | **Required** (164.308(a)(8)) | Annual compliance audit (proposed 164.308(a)(14)) | Annual self-review against this checklist. |
| 11 | **BAAs with subcontractors** | **Required** (164.308(b)) | Annual **written verification** from each BA that it deployed the 164.312 safeguards, with a written analysis and certification | Keep a vendor register with BAA status. Expect customers to start asking **us** for annual written security verification. |
| 12 | **Facility and device security** | Workstation use and security standards; device and media controls, disposal and re-use (164.310) | — | Full-disk encryption, screen lock, OS auto-update, endpoint protection, **no PHI on personal phones** unless managed with MDM, media sanitization (NIST 800-88). |
| 13 | **Access control: unique user IDs** | **Required** (164.312(a)(2)(i)) | — | No shared accounts, anywhere. |
| 14 | **Emergency access procedure** | **Required** (164.312(a)(2)(ii)) | — | Break-glass procedure documented. |
| 15 | **Automatic logoff** | Addressable (164.312(a)(2)(iii)) | Would become mandatory | Session timeouts in the app and admin consoles. |
| 16 | **Encryption at rest** | **Addressable** (164.312(a)(2)(iv)) | **Mandatory**, with limited exceptions | Encrypt everything. This is effectively expected, and properly encrypted PHI is not "unsecured PHI", so losing it is not a reportable breach (Section 5). |
| 17 | **Audit controls (logging)** | **Required standard** (164.312(b)) | — | App-level audit log of who viewed or exported which record, plus cloud audit logs (for example CloudTrail). Keep logs free of PHI or treat them as PHI. |
| 18 | **Integrity** | Standard required; authentication mechanism addressable (164.312(c)) | — | Checksums and versioning on stored files. |
| 19 | **Person or entity authentication** | **Required standard** (164.312(d)) | **MFA mandatory** | **MFA on every account that can reach PHI.** OCR settlements repeatedly cite weak authentication (Section 6). |
| 20 | **Transmission security / encryption in transit** | Addressable (164.312(e)) | **Mandatory** | TLS 1.2+ everywhere; SFTP or HTTPS for file exchange; no unencrypted email of PHI. |
| 21 | **Asset inventory and network map** | Implied by the risk analysis | **Explicitly required**: written technology asset inventory and a network map of how ePHI moves | A spreadsheet of every system, vendor, device and data flow. Cheap to do now. |
| 22 | **Vulnerability scanning and pen testing** | Implied by the risk analysis | Scans at least every 6 months; pen test at least every 12 months | Enable cloud-native scanning. Budget a pen test once we have paying customers. |
| 23 | **Policies and documentation; 6-year retention** | **Required:** written policies; keep documentation "for **6 years** from the date of its creation or the date when it last was in effect, whichever is later" (164.316(b)(2)(i)) | — | Keep a versioned `/compliance` folder: policies, risk analysis, training logs, BAAs, incident log, access reviews. Retain 6+ years. |

**Free government frameworks to use instead of inventing our own:**
- **HHS 405(d) HICP, Technical Volume 1: Cybersecurity Practices for Small Healthcare Organizations (2023 edition).** Ten practices for organizations without dedicated IT/security staff. PDF (seen in search results): https://hhscyber.hhs.gov/Documents/HICP/tech-vol1-508.pdf ; main volume: https://hhscyber.hhs.gov/Documents/HICP/HICP-Main-508.pdf
- **NIST SP 800-66 Rev. 2** (February 2024), *Implementing the HIPAA Security Rule: A Cybersecurity Resource Guide*. Maps each Security Rule standard to NIST CSF and SP 800-53 controls, and states that following it does not guarantee compliance. https://csrc.nist.gov/pubs/sp/800/66/r2/final ; PDF: https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-66r2.pdf
- **HHS/ONC SRA Tool** (opened): https://www.healthit.gov/topic/security-risk-assessment-tool . The disclaimer says use is informational and does not guarantee compliance.
- **HHS Guidance on Risk Analysis** (HHS page, via search snippet; "last reviewed July 26, 2013"): https://www.hhs.gov/hipaa/for-professionals/security/guidance/guidance-risk-analysis/index.html

**Why risk analysis comes first.** OCR's **Risk Analysis Initiative** started in October 2024. Its first action, against Bryan County Ambulance Authority ($90,000), was announced 2024-10-31. OCR describes failure to conduct an accurate and thorough risk analysis as the most commonly identified Security Rule violation in its investigations (as summarized by Arent Fox Schiff, https://www.afslaw.com/perspectives/health-care-counsel-blog/ocrs-risk-analysis-initiative-lessons-recent-hipaa , and TechTarget, https://www.techtarget.com/healthtechsecurity/feature/HIPAA-compliance-in-the-era-of-OCRs-risk-analysis-initiative ; secondary sources). Every BA settlement in Section 6 cites a missing or inadequate risk analysis.

**Sources:**
- 45 CFR 164.306: https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-164/subpart-C/section-164.306
- 45 CFR 164.308: https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-164/subpart-C/section-164.308
- 45 CFR 164.310: https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-164/subpart-C/section-164.310 *(not re-read in full for this note)*
- 45 CFR 164.312: https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-164/subpart-C/section-164.312
- 45 CFR 164.316: https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-164/subpart-C/section-164.316
- 45 CFR 164.530: https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-164/subpart-E/section-164.530
- The NPRM items in the "Proposed" column were checked against the NPRM full text on govinfo: 72-hour restore (proposed 164.308(a)(13)); scans "no less frequently than once every six months"; compliance audit (proposed 164.308(a)(14)); BA written verification "at least once every 12 months"; removal of the addressable/required distinction (proposed 164.306(c)); asset inventory and network map. Also checked in that text: access terminated "no later than one hour after" employment ends, and other entities notified "no later than 24 hours" after access changes (proposed 164.308(a)(9)). The pen-test frequency was **not re-verified line by line**.

---

## 4. Minimum necessary and de-identification

**Minimum necessary (164.502(b), 164.514(d)).** When using, disclosing or requesting PHI, a covered entity **or business associate** must "make reasonable efforts to limit PHI to the minimum necessary to accomplish the intended purpose." For us:
- Ask customers only for the fields we need. An 835 underpayment audit needs claim, payer, CPT and amount data. It rarely needs diagnosis narratives or full DOBs.
- Restrict internal access by role.
- Strip PHI from logs, analytics, error trackers and support tickets.
- Exceptions include disclosures to providers for treatment and disclosures to the individual. The 2026 final rule adds an exception for individual-level care coordination, effective 2027.
- HHS guidance (HHS page, via search snippet): https://www.hhs.gov/hipaa/for-professionals/privacy/guidance/minimum-necessary-requirement/index.html

**De-identification (164.514(b)).** Properly de-identified data is not PHI, so HIPAA no longer applies to it. There are two methods:
1. **Safe Harbor (164.514(b)(2)).** Remove all **18 identifiers** for the individual and their relatives, employers and household members, and have **no actual knowledge** that what remains could identify anyone. The 18 identifiers:
   1. Names
   2. Geographic units smaller than a state (the first 3 ZIP digits are allowed only if that area has more than 20,000 people; otherwise use 000)
   3. All date elements except year that relate to the individual (birth, admission, discharge, death), plus ages over 89 (aggregate as 90+)
   4. Phone numbers
   5. Fax numbers
   6. Email addresses
   7. SSNs
   8. Medical record numbers
   9. Health plan beneficiary numbers
   10. Account numbers
   11. Certificate and license numbers
   12. Vehicle identifiers
   13. Device identifiers
   14. URLs
   15. IP addresses
   16. Biometric identifiers
   17. Full-face photos and comparable images
   18. Any other unique identifying number, characteristic or code

   **Watch out:** claim numbers, patient control numbers, member IDs and service dates in 835/837 files are all identifiers. Safe Harbor 835 data therefore loses service dates, keeping only the year.
2. **Expert Determination (164.514(b)(1)).** A qualified statistical expert determines that "the risk is very small" of re-identification by an anticipated recipient, and documents the methods. This keeps more useful data, such as dates and 3-digit ZIPs, but costs money for the expert.

- **Re-identification codes (164.514(c))** are allowed only if the code is not derived from patient information and the key is not disclosed.
- **Hashing or pseudonymizing an MRN is not de-identification by itself** (law-firm commentary, Morgan Lewis 2026: https://www.morganlewis.com/pubs/2026/06/feeding-the-machine-improving-population-health-analyses-through-ai-tools ).
- HHS de-identification guidance (Nov 2012, HHS page, via search snippet): https://www.hhs.gov/hipaa/for-professionals/special-topics/de-identification/index.html

**Use for prototypes and AI:**
- **Build and demo on synthetic data only.** Our prototypes already do this.
- Use de-identified data for model evaluation only if the **customer's BAA authorizes us to de-identify**.
- Never paste real PHI into a tool without a BAA (Section 7).
- Training models on customer PHI, even inside BAA-covered infrastructure, requires the BAA to permit that use. Many customers will refuse. **Get counsel input.**

**Sources:**
- 45 CFR 164.514: https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-164/subpart-E/section-164.514

---

## 5. Breach Notification Rule (what we do when something goes wrong)

- **Definition (164.402).** A breach is an acquisition, access, use or disclosure of PHI not permitted by the Privacy Rule that compromises its security or privacy. It is **presumed to be a breach** unless we demonstrate a **low probability that the PHI has been compromised**, based on a risk assessment of at least four factors:
  1. the nature and extent of the PHI, including identifiers and likelihood of re-identification;
  2. the unauthorized person who used or received it;
  3. whether the PHI was actually acquired or viewed;
  4. the extent to which the risk has been mitigated.

  There are three narrow exceptions: unintentional good-faith workforce access, inadvertent disclosure between authorized persons, and cases where the recipient couldn't reasonably retain the information. **We carry the burden of proof** (164.414(b)), so document every assessment.
- **Unsecured vs secured PHI (the encryption safe harbor).** Notification duties apply only to **unsecured** PHI. PHI is secured if it is encrypted, or destroyed, per HHS guidance:
  - data at rest: NIST SP 800-111;
  - data in motion: NIST SP 800-52 (TLS), 800-77 or 800-113;
  - destruction: NIST SP 800-88.

  HHS breach guidance (HHS page, via search snippet): https://www.hhs.gov/hipaa/for-professionals/breach-notification/guidance/index.html . Keys must not be stored with the data. *(Whether HHS has updated the FIPS 140-2 reference to 140-3 is **Unverified**.)*
- **Our duty as a BA (164.410).**
  - Notify the **covered entity** "without unreasonable delay and **in no case later than 60 calendar days after discovery**."
  - Discovery is the first day the breach is known, or would have been known with reasonable diligence, to any employee or agent other than the person who committed it.
  - Include the identity of each affected individual, to the extent possible, and the other information the covered entity needs for its notices.
  - **Our BAAs will usually shorten this window to a few days.**
  - Separately, 164.314(a)(2)(i)(C) requires us to report **security incidents**, which are broader than breaches.
- **What the covered entity does (for context; it may contractually delegate tasks to us):**
  - notifies individuals within 60 days (164.404);
  - for **500+ residents of a state or jurisdiction**, notifies prominent **media** (164.406);
  - for **500+ individuals**, notifies **HHS** at the same time as the individual notices (164.408(b));
  - for **fewer than 500**, keeps a **log** and reports to HHS **within 60 days after the end of the calendar year** (164.408(c)).
- **Real-world reminder:** the MMG Fusion settlement (Section 6) cited the BA's **failure to notify its covered-entity customers** of a breach.

**Sources:**
- 45 CFR 164.402: https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-164/subpart-D/section-164.402
- 45 CFR 164.404: https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-164/subpart-D/section-164.404
- 45 CFR 164.408: https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-164/subpart-D/section-164.408
- 45 CFR 164.410: https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-164/subpart-D/section-164.410
- 45 CFR 164.414: https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-164/subpart-D/section-164.414

---

## 6. Penalties and real enforcement against small BAs

### Civil money penalties (45 CFR 160.404, inflation-adjusted in 45 CFR 102.3)

These are the amounts in force for penalties assessed after the 2026-01-28 publication, for violations on or after 2009-02-18. There is **no 2026 adjustment**, so the 2025 figures continue.

| Culpability tier | Min per violation | Max per violation | Calendar-year cap (per 102.3 table) |
|---|---|---|---|
| Did not know (and with reasonable diligence would not have known) | $145 | $73,011 | $2,190,294 |
| Reasonable cause, not willful neglect | $1,461 | $73,011 | $2,190,294 |
| Willful neglect, corrected within 30 days | $14,602 | $73,011 | $2,190,294 |
| Willful neglect, not corrected within 30 days | $73,011 | $2,190,294 | $2,190,294 |

**Lower annual caps in practice.** HHS's 2019 *Notification of Enforcement Discretion* (84 FR 18151, April 30, 2019) says HHS applies lower annual caps by tier. The nominal amounts are **$25,000 / $100,000 / $250,000 / $1,500,000**, "as adjusted for inflation," and the notice is "effective indefinitely." The 102.3 table itself lists the higher single cap. *The current inflation-adjusted values of those lower caps were not in the documents we read (**Unverified**).*

Criminal penalties under 42 U.S.C. 1320d-6 (DOJ) also exist for knowingly obtaining or disclosing PHI. *Not researched here.*

**Sources:**
- HHS, "Annual Civil Monetary Penalties Inflation Adjustment," 91 FR 3665 (2026-01-28), opened: https://www.govinfo.gov/content/pkg/FR-2026-01-28/html/2026-01688.htm
- HHS, "No Adjustment to HHS Civil Monetary Penalty Amounts for 2026," FR Doc. 2026-21524 (scheduled for publication 2026-10-21), opened: https://public-inspection.federalregister.gov/2026-21524.pdf
- 2019 enforcement discretion notice, opened: https://www.govinfo.gov/content/pkg/FR-2019-04-30/html/2019-08530.htm
- 45 CFR 102.3: https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-A/part-102/section-102.3

### OCR settlements with small business associates (risk analysis is the common thread)

| BA (what they do) | Result | Key findings / lesson | Source |
|---|---|---|---|
| **Comstar, LLC** (ambulance **billing** company; ransomware; 585,621 people per HHS) | **$75,000** plus a 2-year corrective action plan (CAP); announced 2025 | Failed to conduct an accurate and thorough risk analysis. This is the closest analog to us. Comstar later paid **$515,000** to MA and CT in state settlements over the same incident (BankInfoSecurity). | HHS press release (via search snippet): https://www.hhs.gov/press-room/hhs-hipaa-comstar-agreement.html ; resolution agreement: https://www.hhs.gov/hipaa/for-professionals/compliance-enforcement/agreements/hhs-hipaa-agreement-comstar/index.html ; state follow-on: https://bankinfosecurity.com/ambulance-billing-firm-pays-515k-fine-to-2-states-in-hack-a-30626 |
| **BST & Co. CPAs** (accounting firm acting as a BA; ransomware) | **$175,000** plus a 2-year CAP; 2025-08-18 | Described as OCR's 10th Risk Analysis Initiative action. Shows that "we're just an accountant/vendor" is no defense. | HHS press release (via search snippet): https://www.hhs.gov/press-room/hhs-ocr-bst-hipaa-settlement.html |
| **MMG Fusion, LLC** (dental software BA; breach affecting about 15 million) | **$10,000** plus a 3-year CAP; 2026-03-05. The small amount reflected the company's financial condition. | No risk analysis, **failed to notify affected covered entities**, impermissible disclosure. | HHS press release (via search snippet): https://www.hhs.gov/press-room/ocr-mmg-fusion-hipaa-agreement.html |
| **Consociate Health** (third-party administrator BA) | Resolution agreement and CAP on HHS's site. The amount ($225,000 per a secondary source) is **Unverified**. | HHS page states Consociate "is a business associate ... required to comply with the HIPAA Security Rule." | HHS (via search snippet): https://www.hhs.gov/hipaa/for-professionals/compliance-enforcement/agreements/ra-cap-with-consociate-health/index.html |

**Lessons from these cases:**
- Money is only part of the cost. CAPs run 2–3 years of OCR monitoring.
- State attorneys general can pile on.
- Settlements arrive **years after** the breach. BST took nearly 5 years.
- HHS's resolution agreements index: https://www.hhs.gov/hipaa/for-professionals/compliance-enforcement/agreements/index.html

---

## 7. HIPAA-eligible tools and vendors (who will sign a BAA, and on what plan)

**Ground rules:**
- **No BAA means no PHI.** This applies even to "secure" tools.
- A BAA covers only the **listed services and features**, usually only on specific plans, and often excludes third-party add-ons and beta features.
- **HHS does not certify anything as "HIPAA compliant."** HHS FAQ: HHS "does not endorse or otherwise recognize private organizations' 'certifications' regarding the Security Rule," and an outside certification does not stop HHS from later finding a violation (HHS page, via search snippet): https://www.hhs.gov/hipaa/for-professionals/faq/2003/are-we-required-to-certify-our-organizations-compliance-with-the-standards/index.html . Microsoft's HIPAA page agrees: "There's currently no certification standard that the Department of Health and Human Services approves." Treat "HIPAA certified" badges as marketing. HITRUST and SOC 2 are useful sales signals but not HIPAA approval.
- **HHS cloud computing guidance** (Oct 2016; HHS page, via search snippet): https://www.hhs.gov/hipaa/for-professionals/special-topics/health-information-technology/cloud-computing/index.html

"Opened" means we read the vendor page directly on 2026-12-09. Plans and coverage change often, so **re-check before signing up.**

### Infrastructure and productivity

| Vendor | BAA? | How / plan restrictions | Source |
|---|---|---|---|
| **AWS** | Yes | Accept the BAA in **AWS Artifact**. You can use any service in the account, but PHI may only be processed, stored or transmitted in **HIPAA Eligible Services**. That list (last updated 2026-11-16) **includes Amazon Bedrock (and Bedrock AgentCore), S3, EC2, Lambda, Textract, Comprehend Medical, SES, and RDS** (only the SQL Server, MySQL, Oracle, PostgreSQL, Db2 and MariaDB engines). **Amazon WorkMail was not listed.** Of the Amazon Q products, only Q Business is listed. | Opened: https://aws.amazon.com/compliance/hipaa-compliance/ ; https://aws.amazon.com/compliance/hipaa-eligible-services-reference/ |
| **Google Workspace** | Yes | A super admin accepts the BAA in **Admin console > Account settings > Legal and compliance**. Customers without a signed BAA must not put PHI in Workspace. Covered services include Gmail, Drive (Docs/Sheets/Slides/Forms), Calendar, Chat, Meet, Groups, Vault (if applicable), Voice (managed users only), **Gemini in Google Workspace and the Gemini App** (but **not Gemini in Chrome**). "Additional Google Services" and third-party add-ons are **not** covered. | Opened: https://knowledge.workspace.google.com/admin/compliance/hipaa-compliance-with-google-workspace-and-cloud-identity ; covered-services list opened (Workspace section updated 2026-10-28): https://docs.cloud.google.com/docs/security/compliance/hipaa |
| **Google Cloud** | Yes | Accept the Google Cloud BAA. Only listed covered products are in scope. The list includes "**Generative AI on Agent Platform**" and "**Gemini Enterprise Agent Platform**", which appear to be the current names for Vertex AI generative services. **The mapping from "Vertex AI" to these names is Unverified**; confirm before use. Google AI Studio and consumer Gemini are not covered (Aptible, secondary; **Unverified** with Google). | Opened: https://docs.cloud.google.com/docs/security/compliance/hipaa ; BAA terms: https://cloud.google.com/terms/hipaa-baa |
| **Microsoft 365 / Azure** | Yes | The BAA is included **by default** through the Microsoft Products and Services Data Protection Addendum / Product Terms for customers who are covered entities or BAs. No separate signature is needed. In-scope services include Exchange Online, SharePoint and OneDrive for Business, Teams, Entra ID, Intune, **Microsoft Copilot and Copilot Chat** (M365 commercial), Power Platform and Azure. Azure service-level HIPAA scope is listed in a Service Trust Portal document we did not open. **Azure OpenAI's inclusion in the HIPAA BAA scope is Unverified here.** It appears on Microsoft's FedRAMP High list, which is a different authorization. Separately, Anthropic says Claude in Microsoft Foundry is covered by **Anthropic's** BAA. | Opened: https://learn.microsoft.com/en-us/compliance/regulatory/offering-hipaa-hitech (updated 2026-09-11); https://learn.microsoft.com/en-us/azure/compliance/offerings/offering-hipaa-us |
| **Box** | Yes, **Enterprise tiers only** | Box signs BAAs only for **Enterprise, Enterprise Plus or Enterprise Advanced**. Personal, Starter and Business are excluded, and Business Plus is not listed. The BAA must be in place **before** storing PHI. Partner apps need their own BAAs. | Opened: https://support.box.com/hc/en-us/articles/360044194833-Box-HIPAA-and-HITECH-Overview-and-FAQ |
| **Dropbox** | Yes, team plans | A team admin signs electronically: Admin console > Settings > Account > Team profile > Advanced > "Set up BAA". Available on **Standard, Business, Advanced, Business Plus, Enterprise**. Basic and Plus are not mentioned. E-signing is **US customers only**. | Opened: https://help.dropbox.com/security/business-associate-agreement |
| **Slack** | Yes, **Enterprise plans only** | Requires an Enterprise plan (the page references Enterprise Grid), a signed BAA, agreement to Slack's HIPAA guide, and **DLP monitoring**. PHI is allowed only in messages, files, file names and private channel/DM names. Not for patient communication. No BAA coverage for Marketplace apps. **Free, Pro and Business+: no BAA path shown.** | Opened: https://slack.com/help/articles/360020685594 |
| **Zoom** | Yes | "Zoom for Healthcare ... execut[es] a Business Associate Agreement." Small US practices can accept a BAA online with **Zoom Pro, up to 9 licenses** (Zoom blog, 2021-03-02). Larger accounts go through sales. Some AI features are reportedly disabled under a BAA (HIPAA Journal; **Unverified** with Zoom). | Opened: https://www.zoom.com/en/industry/healthcare/ ; https://www.zoom.com/en/blog/small-healthcare-practices-zoom-licenses-hipaa/ |
| **Paubox (email)** | Yes | Pricing pages say every plan includes a BAA. Paubox Mailbox (standalone) was listed at **$20/mo per mailbox, billed annually**. Prices seen in search snippets; re-check. Alternatively, use Google Workspace or M365 email under their BAAs, with TLS enforced. | Search snippets: https://www.paubox.com/pricing ; https://www.paubox.com/pricing/paubox-mailbox |
| **E-fax** | Varies by product | Vendors including eFax (business and corporate tiers, not Personal), Documo (mFax), iFax and SRFax state they sign BAAs. These are mostly vendor claims and secondary sources. **Unverified for specific plans.** Get the BAA in writing for the exact plan. | eFax: https://efax.com/hipaa-compliance ; SRFax: https://www.srfax.com/more/security-privacy/hipaa-compliance/ (search snippets) |
| **E-signature: Dropbox Sign** | Yes, limited | "Supports HIPAA compliance for customers who are on an **annual Standard or Premium** plan" with a signed BAA and a **minimum contract value**. | Opened: https://help.dropbox.com/security/dropbox-sign-hipaa-compliance |
| **E-signature: DocuSign** | Reportedly yes, on enterprise accounts | An older DocuSign brief says BAAs exist "with customers who have Enterprise accounts." HIPAA Journal says off-the-shelf plans don't include one. **Unverified**; ask DocuSign sales. If the signed documents (for example provider enrollment forms) contain no PHI, a BAA may not be needed. | https://www.docusign.com/en-au/sites/default/files/Industry%20Brief%20-%20DocuSign%20for%20Healthcare%20Providers.pdf (search snippet) |
| **Password managers** | Mostly **no BAA** | 1Password's support page says it is not a BA and does not sign a BAA, because of its zero-knowledge design. Keeper says the same. Bitwarden says it will discuss a BAA through sales (secondary). **Store credentials, not PHI, in the password manager.** HHS's cloud guidance says even "no-view" encrypted storage of ePHI makes a vendor a BA. | https://support.1password.com/hipaa (search snippet); https://www.keepersecurity.com/healthcare-password-management.html (search snippet); https://bitwarden.com/blog/why-use-a-hipaa-compliant-password-manager/ (search snippet) |

### LLM and AI APIs (relevant to our product)

| Vendor | BAA? | Restrictions that matter | Source |
|---|---|---|---|
| **Anthropic (Claude API)** | Yes | The BAA covers "HIPAA-ready services": the **first-party API** (after the BAA is signed and Anthropic enables HIPAA for the org), **Claude in Microsoft Foundry**, and Claude **Enterprise** (once the Primary Owner activates HIPAA). **Not covered:** Batch API, Files API, Skills API, Code Execution, Web Fetch, the Claude Console, connectors/MCP, beta features, the mobile app, and consumer plans. "Covered Models require 30-day data retention and aren't available with ZDR enabled unless Anthropic expressly authorizes it." The BAA covers only the one organization that accepted it. | Opened: https://privacy.claude.com/en/articles/8114513 |
| **OpenAI API** | Yes | Self-serve for org admins: Settings > Organization > General > HIPAA compliance support. Requires "an established history of API usage". Otherwise contact baa@openai.com. **Cannot be disabled once enabled.** Check OpenAI's "HIPAA eligible products and functionality" article for covered endpoints (**not opened**). OpenAI's HIPAA guide makes API coverage contingent on a "Modified Retention" feature (Modified Abuse Monitoring or Zero Data Retention) (search snippet, https://cdn.openai.com/osa/hipaa-guide.pdf ). **ChatGPT:** a BAA is available for sales-managed **Enterprise/Edu**; "We do not offer a BAA for ChatGPT Business." Free and Plus are not mentioned, so there is no BAA path. | Opened: https://help.openai.com/en/articles/8660679 |
| **AWS Bedrock** | Yes, under the AWS BAA | Listed as a HIPAA Eligible Service. This is a common route to Claude and other models under one AWS BAA. | Opened: https://aws.amazon.com/compliance/hipaa-eligible-services-reference/ |
| **Azure OpenAI** | Likely, under the Microsoft BAA, but **Unverified** | See the Microsoft row. Confirm in the Service Trust Portal's compliance-offerings appendix. | — |
| **Google Vertex AI / Gemini** | Yes for listed "Agent Platform" generative AI services under the Google Cloud BAA, **naming Unverified** | See the Google Cloud row. The Gemini App is covered under the **Workspace** BAA, but consumer Gemini accounts are not. | Opened: https://docs.cloud.google.com/docs/security/compliance/hipaa |

### Do NOT use with PHI

- **Consumer Gmail and personal Google accounts.** The Workspace BAA is accepted in the Workspace Admin console, which consumer accounts don't have. *(We found no Google page that says "consumer Gmail is not covered" in those words; this is an inference.)*
- **Consumer ChatGPT (Free, Plus, Business),** consumer Claude (Free, Pro, Max), consumer Gemini and Google AI Studio. None of these is covered by a BAA (see the AI table). Also don't use browser AI extensions that read our screen.
- **Slack Free, Pro or Business+.** BAA support is Enterprise only.
- **Box Personal, Starter or Business;** Dropbox Basic or Plus.
- **Zoom without an accepted BAA;** personal Zoom accounts.
- **Personal phones, laptops and texting (SMS/iMessage/WhatsApp) for PHI** unless the device is company-managed (MDM, encryption, remote wipe) and the app is covered by a BAA. *(General best practice per 164.310 and 164.312, not a specific HHS rule.)*
- **Non-BAA services in a BAA-covered account,** for example an AWS service not on the eligible list. Also: third-party Slack, Google or Box add-ons, and Anthropic or OpenAI endpoints excluded from the BAA (Batch and Files APIs for Anthropic).
- **Error trackers, analytics and session-replay tools** (Sentry-type, product analytics) unless they have a BAA **or** we scrub PHI before sending. *Specific vendors not researched.*

---

## 8. State law overlay (brief; needs counsel)

HIPAA is a floor. State laws that are more protective still apply, and several reach businesses like ours directly:
- **All 50 states have data-breach notification laws.** Many cover medical or health-insurance information and SSNs, which appear in Medicaid applications. Deadlines and attorney-general notice thresholds differ from HIPAA's.
- **California's Confidentiality of Medical Information Act (Civil Code 56 et seq.)** reaches beyond HIPAA-covered entities. Under 56.06, businesses that maintain medical information can be treated as providers. Recipients must keep the same confidentiality as providers. It includes private rights of action and penalties of up to $25,000 per willful violation (per secondary summaries, e.g. https://california.public.law/codes/civil_code_section_56.10 ).
- **Texas HB 300 (Health & Safety Code ch. 181)** defines "covered entity" more broadly than HIPAA. It reportedly requires employee training on state and federal PHI law within 90 days of hire, with signed acknowledgments kept for 6 years (§181.101, per secondary sources; **statute text not verified**): https://texas.public.law/statutes/tex._health_&_safety_code_section_181.101
- **Other overlays:**
  - state consumer health-data laws (for example Washington's My Health My Data Act; **not researched**);
  - **42 CFR Part 2** if any substance-use-disorder treatment records come through claims (Part 2's 2024 rule required compliance by 2026-02-16, per HIPAA Journal);
  - state Medicaid agency contract and data-use terms, if we ever contract with a state.

**Action:** before launching in a state, have counsel produce a one-page state addendum covering breach-notice deadlines, AG notice, training mandates and any private right of action.

---

## 9. One-page "Before first PHI" checklist

> Tick every box **before** a customer sends real PHI. Keep evidence (PDFs, screenshots, dated docs) in `/compliance`, retained for 6+ years.

**Roles and legal**
- [ ] Written role analysis: for each workflow (claims/835, enrollment, resident Medicaid apps), are we a BA, a subcontractor-BA, or not a BA? Reviewed by a healthcare attorney.
- [ ] Security Official designated in writing (Founder A); Privacy Officer designated (Founder B).
- [ ] **Customer BAA template** meeting 164.504(e), based on the HHS sample provisions and reviewed by counsel. It should include our breach-notice timeline, subcontractor flow-down, return/destroy terms, and any de-identification or AI-use permissions we need.
- [ ] Process for reviewing customer-paper BAAs (notice windows, indemnity, insurance, offshore limits).
- [ ] Cyber liability insurance quote obtained or bound (many BAAs require it).

**Vendors**
- [ ] Vendor and asset inventory with a data-flow map (which systems touch PHI).
- [ ] **Signed or accepted BAA with every vendor that touches PHI** (cloud, email, storage, AI API, e-fax, backup, logging). Plan tier and covered features verified. Copies saved.
- [ ] Non-BAA tools blocked from PHI by policy (and by technical controls where possible).

**Security Rule (current law, built toward the 2025 proposal)**
- [ ] **Written risk analysis** completed (HHS SRA Tool or a NIST 800-66r2 based template), plus a **risk management plan** with owners and dates.
- [ ] Written policies, short and real: access control, acceptable use, device/BYOD, encryption, backup and contingency, incident response and breach, sanctions, vendor management, minimum necessary, document retention.
- [ ] **MFA everywhere** (cloud console, email, code repo, app admin, AI provider console).
- [ ] Unique user IDs; no shared logins; least-privilege roles; offboarding checklist.
- [ ] **Encryption at rest** (cloud KMS, full-disk on laptops) and **in transit** (TLS 1.2+, SFTP). Keys separated from data.
- [ ] Audit logging on (cloud audit logs plus app access log); monthly log review scheduled.
- [ ] Laptops: disk encryption, auto-lock, auto-update, endpoint protection. No PHI on personal phones; MDM if any mobile access.
- [ ] Backups automated, encrypted and versioned in a BAA-covered service. **Restore test done and documented.**
- [ ] Incident response plan with the 4-factor breach assessment template and customer-notice clock. Contact list for counsel and insurer.
- [ ] HIPAA and security training completed by both founders (dated record). Texas training if we have Texas exposure.
- [ ] Vulnerability scanning enabled; pen test budgeted for when we have paying customers.

**Data handling**
- [ ] Minimum-necessary data spec per product (which 835/837 fields we actually ingest).
- [ ] Prototypes and demos use **synthetic data only**; dev and test environments contain no real PHI.
- [ ] PHI scrubbed from logs, error tracking, analytics and support tickets.
- [ ] De-identification approach documented (Safe Harbor vs Expert Determination) before any analytics or model work, and only if BAAs permit it.
- [ ] Breach and incident log started (even if empty). Annual evaluation date on the calendar.

### Rough cost and time for a 2-person team

> **All figures below are rough planning ESTIMATES, not sourced quotes,** except where a source is named. Prices vary by vendor, state and scope. Get quotes.

| Item | Estimated cost | Estimated founder time |
|---|---|---|
| Risk analysis (HHS SRA Tool, free) plus risk management plan | $0 (tool is free per HealthIT.gov) | 15–30 hours |
| Policies and procedures (adapted from HICP, NIST 800-66r2 and free templates) | $0–$3,000 (optional template pack or compliance software; **estimate**) | 20–40 hours |
| Healthcare attorney: BAA template, role analysis, review of first customer BAA | $3,000–$10,000 (**estimate**; varies widely) | 5–10 hours |
| Google Workspace or M365 business plan with BAA (2 users) | about $30–$60/month total (**estimate; check current pricing**) | 2–4 hours setup and hardening |
| Cloud (AWS / GCP / Azure) with BAA, encryption, logging, backups | about $50–$300/month at prototype scale (**estimate**) | 10–20 hours |
| HIPAA-capable email add-on (if not using Workspace/M365 email) | Paubox Mailbox listed at $20/mo per mailbox (Paubox pricing page, via search snippet) | 1–2 hours |
| LLM API under BAA (Anthropic, OpenAI or Bedrock) | Usage-based; the BAA itself has no listed fee on the pages we read | 2–5 hours (enablement and feature restrictions) |
| Training (HHS 405(d) free materials, or a paid course) | $0–$300 (**estimate**) | 2–4 hours each |
| Cyber liability insurance | about $1,000–$5,000/year for a tiny startup (**estimate; highly variable**) | 2–4 hours |
| Pen test (later, before larger customers) | about $5,000–$20,000 (**estimate**) | 5–10 hours |
| **Total to "ready for first PHI"** | **about $3,000–$15,000 upfront plus about $100–$500/month (estimate)** | **about 60–120 founder hours, about 3–6 calendar weeks part-time (estimate)** |

---

## Open items and Unverified list (check before relying on them)

1. **Azure OpenAI HIPAA BAA scope.** Confirm in Microsoft's Service Trust Portal "Azure Compliance Offerings" appendix.
2. **Google "Vertex AI" vs "Gemini Enterprise Agent Platform" naming,** and exactly which generative AI features are BAA-covered.
3. **OpenAI's covered endpoints and retention requirements** ("HIPAA eligible products and functionality" article; not opened).
4. **Current inflation-adjusted values of HHS's 2019 enforcement-discretion annual caps.**
5. **Consociate Health settlement amount;** the exact Comstar announcement date.
6. **Zoom AI features under a BAA;** **DocuSign** plan eligibility; specific **e-fax** plan eligibility.
7. **Whether HHS's breach "secured PHI" guidance has been updated** (FIPS 140-2 vs 140-3).
8. **Texas HB 300 statute text** (§§181.001, 181.101); other state health-data laws.
9. **Full text of hhs.gov pages** (BA fact sheet, sample BAA, cloud guidance, de-identification guidance, certification FAQ). Automated fetching was blocked (HTTP 403), so this note relies on search-result snippets of those pages.
10. **Whether HHS de-identification guidance explicitly addresses BAs de-identifying data,** and the BAA language customers will accept for AI use.


---
**Cross-check (2026-12-09, separate search):** Law-firm summaries confirm the Privacy Rule final rule ("Changes to Support Coordinated Care and Individual Engagement and Reduce Regulatory Burdens") was published 2026-11-19. Several give the effective date as 2027-01-18 and compliance as 2027-07-17, a day or two off the dates above. They also say existing BAAs have a transition period ending no later than 2028-01-18. Sources: https://www.dwt.com/blogs/privacy--security-law-blog/2026/11/hhs-finalizes-hipaa-rule-on-access-and-npp-changes , https://www.sheppard.com/insights/blogs/new-hipaa-privacy-rule-update-shortens-record-access-deadlines-impacts-baas , https://www.ebglaw.com/insights/publications/hhs-issues-long-awaited-hipaa-final-rule-on-right-of-access-care-coordination-and-individual-engagement
