# 05 - What happens to stolen Australian data: misuse, fraud and downstream harm

**Stream:** Data misuse and fraud
**As at:** 10 December 2026
**Audience:** fraud teams, regulators, police, victim-support services
**Scope note:** This document describes harm pathways, detection points and mitigations. It does not describe fraud methods in operational detail, ways to get around specific controls, or where stolen data is traded.

**Evidence labels used throughout**
- **KNOWN**: documented in an official source, court record or primary reporting, with a citation.
- **INFERRED**: assessed as likely from patterns in documented cases. Not directly proven for the case named.
- **SPECULATIVE**: plausible, but with little or no public evidence. Flagged as a watch item.

---

## 1. Key judgements

1. **KNOWN.** Scams, not breach-linked identity takeover, account for most of the measurable money lost. Australians reported **$2.18 billion** in combined scam losses in 2025, up 7.8% on 2024 ($2.03b). Investment scams made up $837.7m of that ([NASC Targeting Scams 2025](https://www.nasc.gov.au/system/files/targeting-scams-report-2025.pdf)). Public data cannot reliably split out the share of these losses that used breached data.
2. **KNOWN.** Misuse after a breach has been proven for some specific breaches, but the documented cases are small next to the size of those breaches:
   - **Optus 2022:** one SMS extortion offender, 92+ customers targeted, no payments found ([AFP](https://afp.gov.au/news-centre/media-release/sydney-man-sentenced-over-data-breach-sms-scam)).
   - **Medibank 2022:** sensitive health records published. Victoria Police linked more than 11,000 ReportCyber incidents to the dataset ([iTnews, Mar 2024](https://www.itnews.com.au/news/australian-police-link-over-11000-cybercrime-incidents-to-medibank-breach-606023)).
   - **Western Sydney University 2025:** stolen data was confirmed to have been used in fraudulent emails sent to the university community ([WSU notice](https://www.westernsydney.edu.au/news/cyber-details/october-23-2025)).
   - **Superannuation, April 2025:** credential stuffing led to direct theft of $500,000 from four AustralianSuper members ([Guardian](https://www.theguardian.com/australia-news/2025/apr/04/australian-super-funds-compromised-cybersecurity-data-breach-hack)).
3. **KNOWN.** Government-service identity is a proven, high-value pathway. The ATO disclosed that more than **$557m** was fraudulently claimed in under two years to February 2023. Reporting tied part of this to credentials and identity data exposed in the Optus and Medibank breaches ([ABC](https://www.abc.net.au/news/2023-07-26/ato-reveals-cost-of-mygov-tax-identity-crime-fraud/102632572)). IDCARE reported that myGov account takeovers and fraudulent superannuation transfers grew through 2024 ([IDCARE](https://www.idcare.org/learning-centre/newsletters/the-year-that-was-a-record-year-for-financial-losses-to-cybercrime)).
4. **KNOWN.** Mobile-number takeover remains a working enabler. ACMA has taken six enforcement actions in a year, and telcos have paid about $5m in penalties over 18 months. One telco's weakness allowed 10 unauthorised ports with losses above $45,000 ([ACMA, May 2026](https://www.acma.gov.au/articles/2026-05/compliance-net-tightens-mobile-number-fraud)). IDCARE reported that port-out cases doubled in 2024, with an average loss of $23,000.
5. **INFERRED.** The main downstream use of very large contact-data breaches is to make scam and phishing campaigns more targeted and more believable. This covers Qantas 2025 (5.7m records, leaked October 2025), and Woolworths (10.3m records advertised for sale) and Australia Post (5m customers) in December 2026. Direct identity takeover is a lesser use. Public evidence that links specific losses to a specific breach is still thin.
6. **INFERRED.** The "mosaic" risk is growing. Several overlapping breaches since 2022 have exposed licence numbers, passports, Medicare numbers, dates of birth, addresses and contact details. Combined, these make records more useful for impersonation than any single breach would. Data from 2022 to 2023 is still useful because dates of birth, Medicare numbers and addresses rarely change.

---

## 2. Harm-pathway table

Typical lags are analytic estimates. "Days" means misuse can begin within days of data being published or leaked. "Years" means the data stays useful long term.

| Data type | Main misuse | Likely users | Typical lag | Detection signals | Australian safeguards | Evidence |
|---|---|---|---|---|---|---|
| Identity documents (licence, passport, Medicare) | New-account and credit fraud, impersonation in identity checks, opening mule accounts, takeover of government services | Domestic identity-fraud groups, mule networks, offshore scam groups | Weeks to years (documents are valid for many years) | Many DVS checks on one credential, CPR or IDLock hits, mismatch between credential age and account age, new accounts using breached documents | DVS, Credential Protection Register and IDLock, new licence card numbers, free replacements paid by the breached company, bank biometric onboarding | KNOWN (CPR blocked 300k+ attempts by Sep 2024) |
| Contact details (name, email, phone, address, DOB) | Targeted phishing and smishing, brand impersonation, scam lead lists, "breach follow-up" scams | Offshore scam centres, phishing-kit operators, opportunistic local offenders | Days to months | Wave of brand-impersonation messages after a breach announcement, reports to Scamwatch that name the breached brand | SMS Sender ID Register (mandatory from 1 Jul 2026), telco Scam Code blocking, NASC takedowns, SPF (from 2027) | KNOWN (Optus SMS extortion, WSU emails), INFERRED for Qantas, Woolworths and Australia Post |
| Mobile number plus identity data | SIM swap or port-out, interception of one-time codes, bank and super account takeover | Domestic account-takeover crews | Days to weeks | Port request soon followed by a password reset, new device enrolment, change of payee | ACMA pre-port verification standard (2020), telco enforcement, bank behavioural analytics | KNOWN |
| Credentials (reused passwords, infostealer logs) | Credential stuffing, account takeover (super, retail, myGov), loyalty-points theft | Account-takeover crews, initial-access brokers | Hours to months | Spikes in failed logins, logins from new devices or residential proxies, contact-detail changes before a withdrawal | MFA (super funds after April 2025), myGov passkeys, bot protection | KNOWN (super funds, April 2025) |
| Financial data (card, bank details) | Card-not-present fraud, payment redirection, targeting for bank impersonation | Card-fraud rings, BEC groups | Days | Card testing, invoice or bank-detail change requests | Confirmation of Payee (2025, 150m+ uses), card scheme controls, ABA Scam-Safe Accord | KNOWN (ABS: 2.3m card-fraud victims in 2024-25) |
| Health and other sensitive data | Public shaming and leak-site publication, attempted extortion of individuals, possible discrimination or coercion | Ransomware and extortion groups, opportunistic extortionists | Days to weeks (leaks), indefinite (coercion risk) | Data on leak sites, victims contacted about their condition, requests to remove content | Court injunctions (Genea, Qantas, HWL Ebsworth), sanctions (Ermakov), OAIC action, eSafety | KNOWN (Medibank, Genea publication), SPECULATIVE (discrimination) |
| Government identifiers (TFN, myGov, Centrelink CRN) | Fraudulent tax refunds and BAS claims, diverted welfare payments, super early-release and rollover fraud | Organised identity-fraud groups | Weeks to months, timed to tax season | Changes to ATO bank or contact details, new myGov linking, sudden amendments | ATO fraud analytics, Tax Ombudsman review (2026), myGov passkeys, Digital ID Act 2024 accreditation | KNOWN ($557m ATO) |
| Biometrics and voice samples | Deepfake or voice-clone impersonation, attempts to defeat biometric checks | Scam centres, BEC groups | Indefinite (biometrics cannot be changed) | Payment requests made by video or voice, unusual liveness-check failures | Liveness detection, call-back rules, Digital ID accreditation | KNOWN for public-figure deepfakes (ASIC), SPECULATIVE for use of breached biometrics |
| Corporate and legal files | Commercial advantage, litigation leverage, extortion, BEC research, possible insider trading | Ransomware groups, competitors (speculative), state actors (speculative) | Weeks to years | Leak-site publication, unusual trading before an announcement | Injunctions, ASIC market surveillance, OAIC | KNOWN publication (HWL Ebsworth), SPECULATIVE trading misuse |
| Bulk demographic or loyalty data | Target lists for scams, segmentation (age, location, spend), profiling of officials | Scam syndicates, data brokers, foreign intelligence (speculative) | Months to years | Data advertised for sale, more scam targeting of a particular group | Privacy Act reforms and OAIC, NASC victim notification, ASD | KNOWN advertisement (Woolworths, Dec 2026), INFERRED use |

---

## 3. Documented case evidence: what is proven and what is feared

### Optus (September 2022, about 9.5m people; 2.1m identity document numbers)
- **KNOWN:** About 2.1m customers had identity document numbers taken ([ACS Information Age](https://ia.acs.org.au/article/2022/optus-confirms-2-1m-customer-id-numbers-stolen.html)). The government required Optus to pay for replacement passports and licences ([Reuters](https://www.reuters.com/technology/australia-tells-singtel-owned-optus-pay-cost-replacing-hacked-id-documents-2022-09-29/), [Guardian](https://www.theguardian.com/australia-news/2022/sep/27/optus-data-breach-australians-will-be-able-to-change-their-drivers-licence-with-telco-to-pay)).
- **KNOWN:** A Sydney man used 10,200 records that had been posted online to send blackmail texts demanding $2,000 to at least 92 customers. The AFP found no evidence that anyone paid. He was arrested on 6 October 2022 under Operation Guardian and sentenced on 7 February 2023 to an 18-month Community Correction Order ([AFP](https://afp.gov.au/news-centre/media-release/sydney-man-sentenced-over-data-breach-sms-scam)).
- **KNOWN:** The Credential Protection Register was created in response. By September 2024 it had blocked more than 300,000 attempts to use compromised credentials ([Commonwealth Fraud Prevention Centre](https://www.counterfraud.gov.au/news/general-news/credential-protection-register-lifeline-victims-identity-crime)).
- **KNOWN:** The OAIC filed civil penalty proceedings on 8 August 2025 ([OAIC](https://www.oaic.gov.au/news/media-centre/australian-information-commissioner-takes-civil-penalty-action-against-optus)).
- **Could not verify:** total numbers of replacement passports and licences, and the total replacement cost.

### Medibank (October 2022, 9.7m people)
- **KNOWN:** The attackers published records about abortions and about drug and alcohol treatment on a leak site ([BBC](https://www.bbc.com/news/world-australia-63579985), [Guardian](https://www.theguardian.com/australia-news/2022/nov/10/medibank-hacker-says-ransom-demand-was-us10m-as-purported-abortion-health-records-posted)). Australia, the US and the UK sanctioned Aleksandr Ermakov in January 2024 ([US Treasury](https://home.treasury.gov/news/press-releases/jy2041), [DFAT Minister](https://www.foreignminister.gov.au/minister/penny-wong/media-release/cyber-sanctions-response-medibank-private-cyber-attack)).
- **KNOWN:** Victoria Police told a parliamentary inquiry that Operation Guardian had linked more than 11,000 cybercrime incidents (ReportCyber fraud and identity-theft reports) to the Medibank dataset. It is unclear whether this figure is national or for Victoria only ([iTnews](https://www.itnews.com.au/news/australian-police-link-over-11000-cybercrime-incidents-to-medibank-breach-606023)).
- **KNOWN:** The OAIC civil penalty case began in June 2024 ([OAIC](https://www.oaic.gov.au/news/media-centre/oaic-takes-civil-penalty-action-against-medibank)). The consolidated class action is ongoing; a Full Federal Court privilege ruling was made in 2026 ([HSF Kramer](https://www.hsfkramer.com/notes/employment/2026-posts/australia-briefing-note-medibank-private-limited-v-mcclure-2026-fcafc38)).
- **Feared but not publicly proven:** widespread extortion of individuals over health conditions, and discrimination by employers or insurers.
- **Could not verify:** a reported "$250m settlement approved March 2026" appears only on a low-reliability blog and is treated as unverified.

### Latitude Financial (March 2023)
- **KNOWN:** 7.9m Australian and New Zealand driver licence numbers and 53,000 passport numbers were stolen ([Reuters](https://www.reuters.com/technology/australias-latitude-group-says-79-mln-driver-licence-numbers-stolen-data-theft-2023-03-26/)). Operation Guardian's scope was extended to cover Latitude ([iTnews](https://www.itnews.com.au/news/australian-police-link-over-11000-cybercrime-incidents-to-medibank-breach-606023)).
- **INFERRED:** the licence numbers feed long-tail document fraud.
- **Could not verify:** any public count of frauds attributed to Latitude data.

### MediSecure (2024, about 12.9m people)
- **KNOWN:** Prescription, Medicare and contact data were exposed ([Home Affairs](https://www.homeaffairs.gov.au/about-us/our-portfolios/cyber-security/cyber-coordinator/medisecure-cyber-security-incident)). Threat-intelligence reporting says the data was listed for sale for US$50,000, marked sold, then relisted at a discount ([HIPAA Journal](https://www.hipaajournal.com/medisecure-ransomware-attack/)). This is an example of repeated resale.
- **Could not verify:** any downstream misuse attributed to MediSecure.

### Genea IVF (February 2025)
- **KNOWN:** 940.7GB was taken. Data including medical histories, Medicare numbers and doctors' notes was published on 26 February 2025, and an injunction was obtained ([Guardian](https://www.theguardian.com/society/2025/feb/26/genea-data-breach-hack-ivf-patient-details-leaked-ntwnfb)). Patients have filed a representative complaint ([Proactive Investors](https://www.proactiveinvestors.com.au/companies/news/1081709/genea-faces-representative-complaint-over-data-breach-impacting-hundreds-of-ivf-patients-1081709.html)).
- **Feared:** coercion or exposure involving reproductive health, and risk in family-violence situations.
- **Could not verify:** documented extortion of individual patients.

### Superannuation credential stuffing (March to April 2025)
- **KNOWN:**
  - AustralianSuper: stolen passwords were used to log in to about 600 member accounts, and four members lost a combined $500,000.
  - Rest: about 8,000 members affected, with no funds lost.
  - Hostplus and Australian Retirement Trust were also targeted ([Guardian](https://www.theguardian.com/australia-news/2025/apr/04/australian-super-funds-compromised-cybersecurity-data-breach-hack)).
- **KNOWN:** ASIC (4 February 2026) found that super funds lag behind banks on anti-scam communication. NASC attributes $22m in 2025 losses to super-related scams ([ASIC 26-014MR](https://www.asic.gov.au/about-asic/news-centre/find-a-media-release/2026-releases/26-014mr-asic-urges-super-trustees-to-step-up-and-address-serious-gaps-in-anti-scam-and-fraud-protections)). Super is excluded from the SPF for now.

### myGov and ATO
- **KNOWN:** More than $557m was fraudulently claimed: $237m across 7,500+ taxpayers in 2021-22 and $320m across 8,100 accounts in 2022-23 up to February 2023. Reporting connected credentials from the Optus and Medibank breaches to the linking weakness that was exploited ([ABC](https://www.abc.net.au/news/2023-07-26/ato-reveals-cost-of-mygov-tax-identity-crime-fraud/102632572)).
- **KNOWN:** IDCARE (2024) reported myGov takeovers used to redirect tax refunds and Centrelink payments, and super fraud using credentials from ATO-linked services or past breaches ([IDCARE](https://www.idcare.org/learning-centre/newsletters/the-year-that-was-a-record-year-for-financial-losses-to-cybercrime)). The Tax Ombudsman has scheduled a review of how the ATO manages compromised accounts for 2026 ([IGTO](https://taxombudsman.gov.au/reviews_reports/review-atos-management-of-compromised-accounts/)).
- **Separate issue, not breach-driven:** Operation Protego covers GST refund fraud promoted on social media, which was largely self-identity fraud ([ATO](https://www.ato.gov.au/about-ato/tax-avoidance/the-fight-against-tax-crime/our-focus/refund-fraud/gst-refund-fraud-attempts/operation-protego)).

### Western Sydney University (2025)
- **KNOWN:** A former student was arrested on 25 June 2025. Fraudulent "degree revoked" emails sent on 6 October 2025 used data stolen from the university ([WSU](https://www.westernsydney.edu.au/news/cyber-details/october-23-2025), [ABC](https://www.abc.net.au/news/2025-10-07/nsw-western-sydney-university-data-breach-emails-degrees-revoked/105861146)). This is one of the clearest Australian examples where the link from breach to misuse has been confirmed.

### Qantas (June 2025, about 5.7m records; 5.12m Australians per OAIC)
- **KNOWN:** The breach came from vishing (voice phishing) against a third-party contact-centre platform ([OAIC](https://www.oaic.gov.au/privacy/privacy-assessments-and-decisions/privacy-decisions/Investigation-inquiry-reports/report-into-preliminary-inquiries-of-qantas)). Scattered Lapsus$ Hunters published the data on 11 October 2025 after a ransom deadline passed. It included emails, phone numbers, dates of birth and frequent flyer numbers, but no passports or financial data ([Guardian](https://www.theguardian.com/business/2025/oct/11/hackers-leak-qantas-data-containing-5-million-customer-records-after-ransom-deadline-passes)).
- **KNOWN:** Scamwatch issued an alert on 9 February 2026 about Qantas impersonation scams seen since August 2025. The alert does **not** link these scams to the breach ([Scamwatch](https://www.scamwatch.gov.au/about-us/news-and-alerts/scam-alert-qantas-impersonation-scam)). The OAIC decided not to open a full investigation.
- **INFERRED:** the leaked data increases the targeting and believability of loyalty-points and refund lures.

### Woolworths and Australia Post (December 2026)
- **KNOWN:** Woolworths reported a breach of a database of 14m customers on 4 December 2026. Data on 10.3m customers was advertised for sale by 7 December, including names, dates of birth, addresses, emails, phone numbers and Rewards card numbers. A second incident led Woolworths to shut down online shopping on 8 December ([ABC](https://www.abc.net.au/news/2026-12-07/woolworths-hack-customer-data-on-dark-web/107468870), [Guardian](https://www.theguardian.com/business/2026/dec/08/woolworths-online-shopping-shut-down-across-australia-and-new-zealand-after-second-cyberattack)).
- **KNOWN:** In a separate incident, Australia Post data on 5m customers and 335,000 staff was exposed. Staff data included salary and super fund name ([Guardian](https://www.theguardian.com/business/2026/dec/08/woolworths-online-shopping-shut-down-across-australia-and-new-zealand-after-second-cyberattack)).
- **INFERRED:** surges in brand-impersonation scams (rewards points, parcel delivery) and super-themed scams targeting the exposed staff are likely within weeks.

### Corporate and legal files: HWL Ebsworth (2023)
- **KNOWN:** ALPHV/BlackCat published data for three weeks in June 2023. An injunction followed, the first of its kind in Australia ([HWLE](https://hwlebsworth.com.au/cyber-incident/)).
- **SPECULATIVE:** commercial, litigation or intelligence use of the published files. No public evidence was found.

---

## 4. Scam and fraud networks targeting Australians

- **KNOWN.** Operation Firestorm was launched by the JPC3 in August 2024. By June 2026 the AFP reported five offshore investigations, 560 arrests and 15 scam centres disrupted ([ABC, Jun 2026](https://www.abc.net.au/news/2026-06-08/cambodian-scam-compound-script-targeting-australians-revealed/106773500)).
  - Three Manila centres were taken down.
  - A Bangkok "boiler room" was raided on 16 June 2025: 13 people charged and more than $1.9m taken from Australians in two months ([AFP](https://www.afp.gov.au/news-centre/media-release/busted-police-shut-down-bangkok-based-investment-scam-centre-targeting)).
  - After the Manila romance-baiting raid, NASC warned more than 5,000 potential Australian victims ([NASC 2025](https://www.nasc.gov.au/system/files/targeting-scams-report-2025.pdf)).
- **KNOWN.** A Cambodian compound at O'Smach contained a mock AFP office and a police-impersonation script aimed at Australians. NASC texted 300 people whose details were found in documents there ([ABC](https://www.abc.net.au/news/2026-06-08/cambodian-scam-compound-script-targeting-australians-revealed/106773500)). This is direct evidence that compounds hold lists of Australian targets. The source of those lists is not public.
- **KNOWN.** Crypto ATMs: AUSTRAC set a $5,000 cash limit, mandatory scam warnings and stronger due diligence ([AUSTRAC](https://www.austrac.gov.au/news-and-media/article/scams-fraud-and-other-illicit-activity-austrac-puts-crypto-atm-operators-notice)). Australia has more than 2,000 crypto ATMs handling about $275m a year. Over 100 police referrals were made; most high-volume users were scam victims or coerced money mules. In Tasmania, none of the top 15 users by value was legitimate, with $2.5m lost ([NASC 2025](https://www.nasc.gov.au/system/files/targeting-scams-report-2025.pdf)).
- **KNOWN.** Money mules: in the AFP EMMA9 operation, 18 Australians were arrested. Internationally, 1,000+ arrests were made and 474 recruiters identified ([AFP](https://www.afp.gov.au/news-centre/media-release/eighteen-australians-arrested-millions-stolen-cash-returned-victims)).
- **KNOWN.** Business email compromise and payment redirection: $166.8m lost in 2025 (+9.3%). Remote-access scams: $69.9m (−34.1%) ([NASC 2025](https://www.nasc.gov.au/system/files/targeting-scams-report-2025.pdf)).
- **KNOWN.** Impersonation of government and authority figures: Chinese-authority impersonation scams caused 52.7% of threat-based scam losses reported by people from CALD communities, with a median loss of about $55,000 ([NASC 2025](https://www.nasc.gov.au/system/files/targeting-scams-report-2025.pdf)).
- **INFERRED.** Breached contact data lowers the cost of first contact for these networks, and accurate personal details make impersonation more believable (the "we know your DOB and address" effect). Australian enforcement material does not attribute compound target lists to particular breaches.

---

## 5. Data markets

- **KNOWN.**
  - MediSecure data: listed for sale, marked sold, then relisted by the buyer at half price ([HIPAA Journal](https://www.hipaajournal.com/medisecure-ransomware-attack/)).
  - Qantas data: dumped publicly after extortion failed.
  - Woolworths data: advertised for sale within about three days of the breach ([ABC](https://www.abc.net.au/news/2026-12-07/woolworths-hack-customer-data-on-dark-web/107468870)).
  - The usual sequence is extortion of the company, then a public leak or sale, then resale or wider redistribution.
- **KNOWN.** Infostealer exposure of Australian organisations shows up in commercial threat-intelligence indexes. For example, a state transport agency domain has several hundred infostealer credentials indexed. No authoritative national count of Australian infostealer credentials was found.
- **KNOWN.** AIC survey: 25.3% of respondents said their data was exposed in a third-party breach in 2024, falling to 19.7% in 2025. AIC warns the 2025 figure is understated because data collection ended just before the Qantas breach ([AIC SR59](https://www.aic.gov.au/sites/default/files/2026-06/sr59_cybercrime_in_australia_2025.pdf)).
- **INFERRED.** How long data stays useful:
  - Static identifiers (DOB, Medicare, licence numbers until replaced, health history): years.
  - Contact data: months to a few years.
  - Credentials: days to weeks after disclosure, but much longer where passwords are reused.
- **INFERRED.** Aggregating several breaches ("mosaic") lets offenders pass knowledge-based checks and makes impersonation more believable.

---

## 6. Statistics (one URL per claim)

| Metric | Value | Source |
|---|---|---|
| Combined reported scam losses 2025 (Scamwatch, ReportCyber, AFCX, IDCARE, ASIC) | $2.18b, 481,523 reports | [NASC 2025](https://www.nasc.gov.au/system/files/targeting-scams-report-2025.pdf) |
| Combined losses 2024 | $2.03b, 494,732 reports | [NASC 2025](https://www.nasc.gov.au/system/files/targeting-scams-report-2025.pdf) |
| Combined losses 2021 to 2023 | $1.8b / $3.1b / $2.7b | [NASC 2025](https://www.nasc.gov.au/system/files/targeting-scams-report-2025.pdf) |
| Scamwatch losses 2025 | $334.8m, median $400 | [NASC 2025](https://www.nasc.gov.au/system/files/targeting-scams-report-2025.pdf) |
| IDCARE-reported scam losses 2025 (in NASC data) | $535.8m, 47,589 reports | [NASC 2025](https://www.nasc.gov.au/system/files/targeting-scams-report-2025.pdf) |
| Scamwatch 2026 year to date (1 Jan to 30 Sep) | 138,392 reports, $250.4m (−3%); Scamwatch plus ReportCyber: 184,317 reports, $684m | [Scamwatch](https://www.scamwatch.gov.au/about-us/news-and-alerts/media-update-when-the-shopfront-is-a-scam) |
| Scamwatch plus ReportCyber, Q1 2026 | 60,657 reports, $248.3m | [NASC](https://www.nasc.gov.au/news/thousands-of-scam-websites-taken-down-as-online-scams-continue-to-cost-australians) |
| Age 65+ share of Scamwatch losses 2025 | $88.8m (26.5%), about 17% of population | [NASC 2025](https://www.nasc.gov.au/system/files/targeting-scams-report-2025.pdf) |
| Small-business Scamwatch losses 2025 | $9.5m (−27.9%) | [NASC 2025](https://www.nasc.gov.au/system/files/targeting-scams-report-2025.pdf) |
| Super-related scam losses 2025 | $22m | [ASIC 26-014MR](https://www.asic.gov.au/about-asic/news-centre/find-a-media-release/2026-releases/26-014mr-asic-urges-super-trustees-to-step-up-and-address-serious-gaps-in-anti-scam-and-fraud-protections) |
| IDCARE 2024 | 91,000+ cases; $584m personal losses across 16,500 cases (average $35,400); data breaches the second most common identified source of compromise | [IDCARE](https://www.idcare.org/learning-centre/newsletters/the-year-that-was-a-record-year-for-financial-losses-to-cybercrime) |
| ABS personal fraud 2024-25 | 3.2m people (1 in 7); card fraud 10% (2.3m); scams 2.7% (596,600); identity theft 1.0% (220,400) | [ABS](https://www.abs.gov.au/statistics/people/crime-and-justice/personal-fraud/latest-release) |
| AIC Cybercrime survey 2025 | identity crime and misuse 20.6%; fraud and scams 11.4% (up from 2024); third-party breach exposure 19.7% (2024: 25.3%) | [AIC SR59](https://www.aic.gov.au/publications/sr/sr59) |
| AFCA scam complaints | 2023-24: 10,928; 2024-25: 5,977; 2025-26: 6,706 | [AFCA](https://www.afca.org.au/annual-review-overview-of-complaints) |
| Major-bank scam reimbursement (2021-22, latest ASIC benchmark found) | about 4% of $558m | [Checkrate summarising ASIC REP 761](https://checkrate.com.au/scam-losses/) |
| Card fraud reimbursement 2024-25 | 75% reimbursed (72% in full) | [ABS via Checkrate](https://checkrate.com.au/card-fraud/) |
| Confirmation of Payee | 150m+ uses in first year | [ABA](https://www.ausbanking.org.au/scam-safe-accord/confirmation-of-payee/) |
| Telco scam blocking 2025 | 492.7m calls, 153.5m SMS | [NASC 2025](https://www.nasc.gov.au/system/files/targeting-scams-report-2025.pdf) |
| ASIC takedowns FY26 | 19,400+ (up 182%), including 7,051 fake investment platforms | [ASIC 26-195MR](https://www.asic.gov.au/about-asic/news-centre/find-a-media-release/2026-releases/26-195MR-asic-warns-scammers-are-using-ai-to-spin-vast-webs-of-deception) |
| CPR blocked attempts | 300,000+ (to Sep 2024) | [CFPC](https://www.counterfraud.gov.au/news/general-news/credential-protection-register-lifeline-victims-identity-crime) |
| Mobile number fraud penalties | about $5m in 18 months; 6 enforcement actions in a year | [ACMA](https://www.acma.gov.au/articles/2026-05/compliance-net-tightens-mobile-number-fraud) |

**Caveat:** NASC warns that AFCX figures for 2024 and 2025 are not directly comparable, and that the totals include de-duplication adjustments.

---

## 7. Vulnerable cohorts and secondary harms

- **Older Australians (KNOWN):** the highest median Scamwatch loss ($716) and 26.5% of losses ([NASC 2025](https://www.nasc.gov.au/system/files/targeting-scams-report-2025.pdf)). Investment and romance scams often take superannuation savings (same source).
- **CALD communities (KNOWN):** higher median losses. Authority-impersonation scams make up 52.7% of threat-based scam losses for this group. Job-scam reports from CALD people rose 51.4% ([NASC 2025](https://www.nasc.gov.au/system/files/targeting-scams-report-2025.pdf)).
- **First Nations (KNOWN):** higher median loss, and job-scam reports up 76.3% ([NASC 2025](https://www.nasc.gov.au/system/files/targeting-scams-report-2025.pdf)). Small numbers mean the data should be read with care.
- **People with disability (KNOWN):** job-scam reports up 114%. Main losses were romance ($6.6m) and investment ($5.0m) ([NASC 2025](https://www.nasc.gov.au/system/files/targeting-scams-report-2025.pdf)).
- **Family-violence contexts (INFERRED):** leaked address, health and reproductive data (Medibank, Genea, retail address data) can reveal where survivors live or let abusers coerce them. Survivors usually cannot change these identifiers. No Australian case confirmed to be breach-derived was found.
- **Small business (KNOWN):** payment redirection and BEC losses. The AIC reports more businesses citing staff impacts and legal or regulatory problems ([AIC SR59](https://www.aic.gov.au/publications/sr/sr59)).
- **Mental health and lasting harm (KNOWN):** NASC victim-support data covers people reporting significant financial loss, emotional distress and prolonged uncertainty. 78% of victims who reported a loss in one referral cohort had at least one pre-existing vulnerability, and some were held liable for debts ([NASC 2025](https://www.nasc.gov.au/system/files/targeting-scams-report-2025.pdf)). ACMA's porting-fraud releases point victims to Lifeline and Beyond Blue ([ACMA](https://www.acma.gov.au/articles/2026-05/compliance-net-tightens-mobile-number-fraud)).

---

## 8. Emerging misuse patterns, 2025 to 2026

- **Deepfake endorsements (KNOWN):** ASIC reports generative AI being used to build "vast networks of deepfake websites and endorsements". The most impersonated public figures in FY26 were linked to $7.4m in losses ([ASIC 26-195MR](https://www.asic.gov.au/about-asic/news-centre/find-a-media-release/2026-releases/26-195MR-asic-warns-scammers-are-using-ai-to-spin-vast-webs-of-deception)).
- **AI-assisted sextortion (KNOWN):** reported by IDCARE in 2024.
- **Voice-clone impersonation of relatives or executives (SPECULATIVE in Australia):** widely warned about, but no Australian case with public loss figures was found.
- **AI-personalised phishing using breached data (INFERRED):** follows directly from the availability of Qantas, Woolworths and Australia Post contact data together with LLM tooling. Not yet evidenced in Australian enforcement material.
- **Synthetic identities (SPECULATIVE / INFERRED):** NAB's move to selfie-plus-ID onboarding ([NASC 2025](https://www.nasc.gov.au/system/files/targeting-scams-report-2025.pdf)) suggests banks are worried about onboarding fraud. No published Australian measure of synthetic-identity fraud was found.
- **Government services and super (KNOWN):** myGov takeover, early release of super, and rollover to self-managed super funds (SMSFs) ([IDCARE](https://www.idcare.org/learning-centre/newsletters/the-year-that-was-a-record-year-for-financial-losses-to-cybercrime)). Credential stuffing against super funds in April 2025. Australia Post staff super-fund names exposed in December 2026 (INFERRED to enable targeted super lures).
- **Shift to online contact (KNOWN):** scam reports by text message fell 73.5% from 2023 to 2025 ([NASC 2025](https://www.nasc.gov.au/system/files/targeting-scams-report-2025.pdf)). Online job scams grew sharply. The SMS Sender ID Register became mandatory on 1 July 2026.

---

## 9. Safeguard status

| Safeguard | Status (December 2026) | Source |
|---|---|---|
| Document Verification Service plus Credential Protection Register, IDLock | Operating; IDLock sends notifications when your documents are checked | [IDMatch](https://www.idmatch.gov.au/about-our-services/idlock/how-idlock-works) |
| Mobile pre-port identity verification (Industry Standard 2020) | In force; active enforcement | [ACMA](https://www.acma.gov.au/port-customers-phone-number) |
| SMS Sender ID Register | Mandatory from 1 July 2026 | [NASC 2025](https://www.nasc.gov.au/system/files/targeting-scams-report-2025.pdf) |
| Scams Prevention Framework Act 2025 | Passed February 2025. Sectors designated May 2026. Rules from 1 September 2026; codes and principles from 31 March 2027; penalties up to $50m | [Corrs](https://www.corrs.com.au/insights/developing-the-scams-prevention-framework-treasury-consults-on-draft-rules-and-codes), [G+T](https://www.gtlaw.com.au/insights/click-here-australias-scam-prevention-framework-takes-shape) |
| Confirmation of Payee | Live nationally since mid-2025; all Scam-Safe Accord items reported complete | [ABA](https://www.ausbanking.org.au/scam-safe-accord/confirmation-of-payee/) |
| AUSTRAC crypto ATM conditions | $5,000 limit, warnings, due diligence | [AUSTRAC](https://www.austrac.gov.au/news-and-media/article/scams-fraud-and-other-illicit-activity-austrac-puts-crypto-atm-operators-notice) |
| IDCARE | National victim support (1800 595 160) | [ACMA](https://www.acma.gov.au/articles/2026-05/compliance-net-tightens-mobile-number-fraud) |
| Operation Guardian (JPC3) | Matches ReportCyber reports to breached datasets; expanded beyond Optus and Medibank | [iTnews](https://www.itnews.com.au/news/australian-police-link-over-11000-cybercrime-incidents-to-medibank-breach-606023) |
| Digital ID Act 2024 | In force; accreditation of identity providers | Not independently fetched this session |

**Gaps (assessment):**
- Superannuation is outside the SPF.
- SPF obligations do not apply until 2027.
- There is no public national measure of losses attributable to breaches.
- The ATO has not published updated figures on compromised accounts since 2023.

---

## 10. Detection and mitigation points (for defenders)

1. **Breach-to-brand surge monitoring.** After a breach is announced, track Scamwatch and ReportCyber reports that name the breached brand. Feed sender IDs and URLs to NASC, telcos and the Sender ID Register.
2. **Credential lock-down.** Breached organisations should push affected document numbers to the CPR, and victims should enrol in IDLock. Relying parties should treat DVS "match" results on CPR-flagged credentials as high risk.
3. **Account-change velocity.** A change of contact details followed by a change of bank account or payee, then a withdrawal, rollover or refund, is the core account-takeover pattern in super, myGov and banking.
4. **Port-out correlation.** Telcos and banks should share recent-port signals before high-risk transactions go through.
5. **Victim re-targeting.** Victims of earlier scams and breaches are re-victimised, including through "recovery" scams. Proactive notification has proven useful: NASC texted 5,000+ people after Firestorm and 300 after the O'Smach find.

---

## 11. Could not verify

- Total numbers and total cost of replacement passports and driver licences after Optus, and after Latitude.
- Any court-proven case of identity fraud attributed specifically to Latitude, MediSecure, Genea or Qantas data.
- Whether Medibank data was used for confirmed extortion of individuals beyond publication on the leak site, or for discrimination by employers or insurers.
- The reported $250m Medibank class action settlement (low-reliability source only), and the outcome of the OAIC civil penalty cases against Medibank and Optus.
- Whether the "11,000 incidents" Medibank figure is national or for Victoria only, and how many involved financial loss.
- Updated ATO and myGov compromised-account fraud totals for 2023-24 to 2025-26.
- IDCARE full-year 2025 caseload (only 2024 figures and NASC-included IDCARE scam figures were found).
- Current ASIC bank scam reimbursement rates (only the 2021-22 benchmark of about 4% was found).
- An authoritative national count of Australian credentials in infostealer logs.
- Documented Australian voice-clone (as opposed to video deepfake) losses, and measures of synthetic-identity fraud.
- Downstream misuse of the December 2026 Woolworths and Australia Post data (too recent to assess).
- The Credential Protection Register "750,000 blocked" figure (seen only in a politician's social media post; 300,000 by September 2024 is the official figure used).
- Digital ID Act 2024 implementation status and any abuse of accredited digital ID (no source retrieved this session).
- AUSTRAC enforcement against crypto ATM operators in 2026 beyond the conditions and one refused registration.

*Method note: research used open web sources retrieved on 10 December 2026. The web-search tool's credit allowance ran out partway through, so some items were checked with a secondary search tool, and several were left unverified as listed above.*
