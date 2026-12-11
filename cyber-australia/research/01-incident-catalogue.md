# 01 - Catalogue of major cyber incidents affecting Australia, Jan 2022 to Dec 2026

Research stream 1 of the open-source threat assessment. Compiled 10 December 2026. Machine-readable version: `../data/incidents.json` (54 incidents; validated, parses).

## Method and caveats

- Sources were gathered by live web search and page retrieval on 10 Dec 2026. Primary sources (company/ASX statements, OAIC, ACMA, Home Affairs/NCSC, courts, ministers) are preferred. Reputable press (ABC, Reuters, Guardian, SMH/AFR, iTnews, The Record, SecurityWeek, BleepingComputer) is used where primary pages were not retrievable.
- Two aggregators were used for discovery and for some minor 2026 entries: UpGuard's "23 biggest data breaches in Australia" (updated July 2026) and the IronSights 2026 breach tracker. Entries that rest **only** on an aggregator are flagged as such.
- **Labels used below.** **KNOWN** means stated by the organisation, a regulator or government, or by multiple reputable outlets citing them. **INFERRED** means analyst judgement drawn from known facts. **UNVERIFIED** means an attacker claim, a single press report, or an aggregator-only figure.
- Attribution confidence follows the brief. **government** means a government or police attribution or charge. **researcher** means a credible security firm or researcher assessment. **self-claimed** means only the actor's own leak-site or forum claim. **unattributed** means no public attribution.
- Initial access vectors are given only at a high level, as publicly reported. No operational detail is included.
- Firecrawl search credits ran out late in the research. Some later checks used a search tool that returns links only. Where an entry rests on a page title or a page I could not open, I say so.

## Summary table

| ID | Disclosed | Organisation | Sector | Type | People affected (source) | Actor / confidence | Key outcome |
|---|---|---|---|---|---|---|---|
| AU-2022-01 | 2022-06 (occurred Feb 2022) | Australian Clinical Labs (Medlab) | Health | Ransomware | >223,000 (OAIC) | Quantum / self-claimed | A$5.8m Privacy Act penalty, Oct 2025 (first ever) |
| AU-2022-02 | 2022-09-22 | Optus | Telco | Data theft | ~9.5m (OAIC) | Unattributed | ACMA + OAIC Federal Court proceedings pending |
| AU-2022-03 | 2022-10-13 | Medibank | Health insurance | Ransomware/extortion | 9.7m (Medibank, OAIC, US Treasury) | REvil-linked; Ermakov sanctioned / government | Sanctions Jan 2024; OAIC penalty case pending; APRA capital add-on; class actions |
| AU-2022-04 | 2022-10-14 | MyDeal (Woolworths) | Retail | Data theft | ~2.2m (company) | Unattributed | OAIC notified |
| AU-2023-01 | 2023-07 | ATO / myGov | Federal govt | Account/identity fraud | n/a; ~A$557m false claims (ATO via iTnews) | Fraud networks / government | Taskforce prosecutions |
| AU-2023-02 | 2023-03-16 | Latitude Financial | Finance | Data theft/extortion | ~14m records AU+NZ (company, NZ OPC) | Unattributed | OAIC/NZ joint investigation; rep. complaint; class action |
| AU-2023-03 | 2023-04-28 | HWL Ebsworth | Legal (govt supply chain) | Ransomware | Unknown; ~65 agencies reported | ALPHV/BlackCat / self-claimed | Injunction; NCSC-led response |
| AU-2023-04 | 2023-09-08 | Dymocks | Retail | Third-party | 836,120 (HIBP via UpGuard) | Unattributed | - |
| AU-2023-05 | 2023-09 | Pizza Hut Australia | Retail | Data theft | ~193,000 (company via press) | ShinyHunters / self-claimed | - |
| AU-2023-06 | 2023-11-11 | DP World Australia | Ports | Intrusion/disruption | Employees (number not published) | Unattributed | 4 major ports halted ~3 days |
| AU-2023-07 | 2023-12 | Nissan Oceania | Auto/finance | Ransomware | ~100,000 AU/NZ (company) | Akira / self-claimed | - |
| AU-2023-08 | 2023-12-22 | St Vincent's Health | Health | Data theft | No personal data found (4.3GB credential data) | Unattributed | - |
| AU-2023-09 | 2024-01-02 | Court Services Victoria | State justice | Ransomware | Hearing recordings (no count) | Unattributed (press links to Russian-speaking gang) | - |
| AU-2024-01 | 2024-02 | Tangerine Telecom | Telco | Credential misuse | ~232,000 (company) | Unattributed | - |
| AU-2024-02 | 2024-05-16 | MediSecure | Health (e-scripts) | Ransomware | 12.9m (company/administrators) | Unattributed | Voluntary administration; NCSC-led |
| AU-2024-03 | 2024-04-30 | Firstmac | Finance | Ransomware | Not published | Embargo / self-claimed | - |
| AU-2024-04 | 2024-05-01 | Outabox / clubs NSW & ACT | Hospitality supply chain | Third-party leak/extortion | Up to ~1m (estimate) | Individuals / government (arrest) | Man arrested for blackmail |
| AU-2024-05 | 2024-05-28 | Ticketmaster (Snowflake) | Ticketing / cloud | Third-party credential misuse | AU count not published | ShinyHunters/UNC5537 / researcher | Arrests abroad |
| AU-2024-06 | 2024-05-31 | Ticketek (TEG) | Ticketing | Third-party | Claimed ~30m (unverified) | Self-claimed | - |
| AU-2024-07 | 2024-2025 | Western Sydney University | Education | Data theft | Not consolidated | Former student / government (charged) | NSW Police charge Jun 2025 |
| AU-2025-01 | 2025-02-19 | Genea | Health (IVF) | Ransomware | Not confirmed (~940GB claimed) | Termite / self-claimed | Injunction; class action investigation |
| AU-2025-02 | 2025-03-25 | NSW DCJ Online Registry | State justice | Credential misuse | ~9,000 court documents | Individual / government (charged) | Man charged |
| AU-2025-03 | 2025-04-04 | Super funds (AustralianSuper, Rest, etc.) | Superannuation | Credential stuffing | >20,000 accounts (press); A$500k lost (AustralianSuper) | Unattributed | APRA MFA expectations |
| AU-2025-04 | 2025-04 | Australian Human Rights Commission | Federal govt | Misconfiguration | ~670 docs exposed, ~100 accessed (AHRC) | n/a (error) | - |
| AU-2025-05 | 2025-07-02 | Qantas | Aviation | Third-party / vishing / extortion | 5.7m (Qantas) | Scattered LAPSUS$ Hunters / researcher | Data leaked Oct 2025; OAIC declined to investigate Jul 2026 |
| AU-2025-06 | 2025-08-19 | iiNet (TPG) | Telco | Credential misuse | ~280,000 emails (company) | Unattributed | - |
| AU-2025-07 | 2025-11-11 | IKAD Engineering | Defence industry | Ransomware/extortion | n/a (800GB claimed) | J Group / self-claimed | Reported to ACSC, DISP, AFP |
| AU-2025-08 | 2025-11 | Redback IFV supply chain (MAYA, Israel) | Defence industry (offshore third party) | Hacktivist data theft | n/a | Cyber Toufan / self-claimed | - |
| AU-2026-01 | 2026-01-15 | Vic Dept of Education | State education | Data theft | All govt-school students (count unconfirmed) | Unattributed | Password reset statewide |
| AU-2026-02 | 2026-01 | Prosura | Insurance | Data theft/extortion | ~300,000 (aggregator estimate) | Unattributed | Services offline |
| AU-2026-03 | 2026-02-17 | youX | Fintech | Data theft/extortion | 444,538 (reported) | FulcrumSec / self-claimed | - |
| AU-2026-04 | 2026-02 | VIQ Solutions (courts) | Justice / third party | Offshore subcontract exposure | n/a | Subcontractor / government (OAIC) | OAIC closed inquiries |
| AU-2026-05 | 2026-02-25 | Hazeldenes | Food | Ransomware | Operational | DragonForce / self-claimed (aggregator only) | Production disruption |
| AU-2026-06 | 2026-04-21 | NSW Treasury | State govt | Insider | >5,600 documents | Staff member / government (charged) | Charged |
| AU-2026-07 | 2026-05-01 | Instructure Canvas (Qld Education etc.) | Education / third party | Data theft/extortion | Global claim 275m users (unverified) | ShinyHunters / self-claimed | Vendor deal with hackers |
| AU-2026-08 | 2026-06-10 | Mackay Sugar | Food / agriculture | Ransomware | 2 of 3 mills offline | The Gentlemen / self-claimed | Harvest disruption |
| AU-2026-09 | 2026-09-23 | Services Australia (Medicare stats portal) | Federal govt | AI-agent unauthorised access | Non-sensitive data | OpenAI research agent / government | OpenAI apology; AI incident reporting regime announced |
| AU-2026-10 | 2026-07-22 | Origin Energy | Energy | Insider / outsourced extortion | ~900,000 (Origin) | Ex-outsourced call-centre worker (press) / unattributed | - |
| AU-2026-11 | 2026-08-20 | Quest Apartment Hotels | Hospitality / third party | Data theft | ~1.9m (reported) | Unattributed | ID replacement advice |
| AU-2026-12 | 2026-10 | ABC | Media | Spyware via ads | Few devices | Candiru-linked network / researcher | Devices wiped |
| AU-2026-13 | 2026-10-16 | Canva | Tech | Third-party / extortion | Claimed millions | Seven Deadly Sins / self-claimed | - |
| AU-2026-14 | 2026-10-02 | OFX | Payments | Data theft | Not disclosed | Unattributed | - |
| AU-2026-15 | 2026-11-04 | NSW Health (oral health scheme) | State health | Data theft | Not published | 'bytetobreach' / self-claimed | - |
| AU-2026-16 | 2026-11-16 | Coles | Retail | Intrusion, no data loss found | 0 confirmed | Unattributed | - |
| AU-2026-17 | 2026-11-26 | Flight Centre | Travel / third party | Data theft | ~500,000 (press) | Unattributed | - |
| AU-2026-18 | 2026-12-03 | Monash IVF | Health (IVF) | Data theft/extortion | 18,395 client IDs claimed; 53 financial confirmed | 2027 Dataleaks / researcher | Ransom deadline |
| AU-2026-19 | 2026-12 | ~10 health/aged-care providers | Health/aged care | Data theft/extortion campaign | Claimed tens of thousands | 2027 Dataleaks (SRG-linked) / researcher | Ongoing |
| AU-2026-20 | 2026-12-04 | Woolworths Group | Retail | Data theft (+2nd intrusion 8 Dec) | ~14m records in database (ASX) | Unattributed | Online services suspended |
| AU-2026-21 | 2026-12-08 | Australia Post | GBE / logistics | Data theft | ~5m customers + ~335,000 staff (company) | Unattributed | - |
| AU-2026-22 | 2026-12-09 | NAB | Banking | DDoS | No data loss (NAB) | Unclaimed | Emergency sector briefing |
| AU-2026-23 | 2026-12-03 | Dan Murphy's | Retail | Data theft | <20,000 or >27,000 (conflicting) | Unattributed | - |
| AU-2026-24 | 2026-12-10 | Bunnings | Retail | Data theft | Up to 70,000 (early reports) | Unattributed | - |
| AU-2026-25 | 2026-12-08 | Megaport (Latitude.sh) | Cloud/tech | Intrusion | n/a | Unattributed | ASX trading halt |
| AU-2026-26 | 2026-12-04 | DoorDash | Consumer platform | Data theft (AI-assisted per company) | AU count not published | Unattributed | - |

The year in each ID is broadly the year of occurrence or disclosure. Court Services Victoria (AU-2023-09) occurred in Dec 2023 but was disclosed on 2 Jan 2024.

## Per-incident notes

### 2022

**AU-2022-01 Australian Clinical Labs / Medlab.**
- KNOWN: Breach in Feb 2022. Data of more than 223,000 people was exfiltrated. On 8 Oct 2025 the Federal Court ordered A$5.8m in penalties plus A$400k costs, the first civil penalty under the Privacy Act. ([OAIC](https://www.oaic.gov.au/news/media-centre/australian-clinical-labs-ordered-to-pay-penalties-in-relation-to-medlab-pathology-data-breach-in-first-for-privacy-act); [MinterEllison](https://www.minterellison.com/insights/2025/10/australian-clinical-labs-to-pay-penalties))
- UNVERIFIED (claim): the Quantum ransomware attribution comes from leak-site reporting summarised by [UpGuard](https://www.upguard.com/blog/biggest-data-breaches-australia).

**AU-2022-02 Optus.**
- KNOWN: OAIC alleges that between Oct 2019 and Sep 2022 Optus seriously interfered with the privacy of about 9.5m Australians. It filed proceedings on 8 Aug 2025. ([OAIC](https://www.oaic.gov.au/news/media-centre/australian-information-commissioner-takes-civil-penalty-action-against-optus))
- KNOWN: ACMA has also sued in the Federal Court ([ACMA](https://www.acma.gov.au/acma-statement-2022-optus-data-breach)). It alleges a long-unfixed access-control coding error ([mi-3](https://www.mi-3.com.au/20-06-2024/optus-failed-protect-customers-acma-court-documents-reveal)).
- KNOWN: Optus lost its bid to keep the Deloitte report privileged ([Guardian](https://www.theguardian.com/business/2023/nov/10/optus-cyber-attack-report-released-secret-court-case-deloitte)).
- Could not confirm any penalty judgment in either case as of Dec 2026. A July 2026 Optus filing concerns a *different* ACMA case, about the Sept 2025 Triple Zero outage. ([SGX filing](https://links.sgx.com/1.0.0/corporate-announcements/LX3HU57SY83ZJH2Y/897891_Optus_30072026.pdf))

**AU-2022-03 Medibank.**
- KNOWN: 9.7m current and former customers affected. Australia, the US and the UK sanctioned Russian national Aleksandr Ermakov, linked to REvil, in Jan 2024 ([US Treasury](https://home.treasury.gov/news/press-releases/jy2041); [BBC](https://www.bbc.com/news/world-australia-68064850)).
- KNOWN: Regulators describe the access route as contractor credentials used on a VPN without MFA ([BankInfoSecurity](https://www.bankinfosecurity.com/australian-regulators-detail-medibank-hack-vpn-lacked-mfa-a-25539)).
- KNOWN: OAIC civil penalty proceedings were filed on 5 Jun 2024 ([OAIC](https://www.oaic.gov.au/news/media-centre/oaic-takes-civil-penalty-action-against-medibank)). As of Oct 2026 a request to hear them alongside the consumer class action was being argued ([Nine](https://www.nine.com.au/australia-news/vic/medibank-facing-dual-court-actions-over-data-hack-20261002-p612i8.html)).
- Attribution confidence: government.

**AU-2022-04 MyDeal.**
- KNOWN: About 2.2m customers. A compromised credential was used to reach the CRM. ([Woolworths](https://www.woolworthsgroup.com.au/au/en/our-newsroom/latest-news/2022/mydeal-data-breach-notification.html); [BleepingComputer](https://www.bleepingcomputer.com/news/security/mydeal-data-breach-impacts-22m-users-stolen-data-for-sale-online/))

### 2023

**AU-2023-01 ATO / myGov fraud.**
- KNOWN: Attackers lodged about A$557m in false claims after linking ATO accounts through myGov ([iTnews](https://www.itnews.com.au/news/ato-attackers-filed-557-million-in-false-claims-598448)). The ATO disputes some public characterisations ([ATO](https://www.ato.gov.au/media-centre/correcting-the-record-on-operation-protego)).
- INFERRED: this is an identity-system abuse and fraud problem, not a network intrusion.

**AU-2023-02 Latitude Financial.**
- KNOWN: About 14m records across Australia and New Zealand, including about 7.9m driver licence numbers. The estimate was revised up from about 328,000.
- KNOWN: A ransom was demanded and refused. A joint OAIC and NZ investigation and an OAIC representative complaint followed. ([OAIC](https://www.oaic.gov.au/news/media-centre/oaics-action-in-relation-to-the-2023-latitude-data-breach-and-information-to-update-and-assist-individuals); [NZ OPC](https://www.privacy.org.nz/tuhono-connect/statements-media-releases/new-zealand-australia-investigation-into-latitude-breach-begins/); [SecurityWeek](https://www.securityweek.com/14-million-records-stolen-in-data-breach-at-latitude-financial-services/))
- Vector as reported: stolen employee credentials used to access two service providers ([UpGuard](https://www.upguard.com/blog/biggest-data-breaches-australia)).
- Outcome of the OAIC investigation: not found.

**AU-2023-03 HWL Ebsworth.**
- KNOWN: The firm became aware on 28 Apr 2023. ALPHV/BlackCat claimed about 3.6TB and leaked about 1.5TB. The OAIC confirmed its own files were included. ([SecurityWeek](https://www.securityweek.com/australian-government-says-its-data-was-stolen-in-law-firm-ransomware-attack/))
- KNOWN: About 65 Commonwealth agencies were reported affected ([BankInfoSecurity](https://www.bankinfosecurity.com/australian-law-firm-hack-impacted-65-government-agencies-a-23110); [Lawyers Weekly list](https://www.lawyersweekly.com.au/politics/38836-complete-list-of-government-agencies-affected-by-hwl-ebsworth-hack-revealed)). The National Cyber Security Coordinator later concluded its formal response ([Lawyers Weekly](https://www.lawyersweekly.com.au/biglaw/38157-national-cyber-security-coordinator-concludes-formal-response-to-hwl-ebsworth-hack)).
- Attribution confidence: self-claimed.

**AU-2023-04 Dymocks.** 836,120 records exposed via a third-party provider (HIBP figure via [UpGuard](https://www.upguard.com/blog/biggest-data-breaches-australia)). I could not open a primary Dymocks statement.

**AU-2023-05 Pizza Hut Australia.**
- KNOWN: About 193,000 customers ([Yahoo Finance AU](https://au.finance.yahoo.com/news/pizza-hut-hack-193000-aussies-have-data-stolen-031331482.html)).
- UNVERIFIED: ShinyHunters claimed about 1m records ([Bitdefender](https://www.bitdefender.com/en-au/blog/hotforsecurity/pizza-hut-australia-leaks-one-million-customers-details-claims-shinyhunters-hacking-group)).

**AU-2023-06 DP World Australia.**
- KNOWN: Intrusion detected on 10 Nov 2023. Operations were shut at the Sydney, Melbourne, Brisbane and Fremantle terminals ([Cyber Daily](https://www.cyberdaily.au/security/9807-dp-world-australia-shuts-down-ports-after-significant-cyber-incident)). Employees' personal data was stolen; client data was not ([AFR](https://www.afr.com/companies/transport/minister-lashes-dp-world-hack-failure-20231128-p5eney)).
- UNVERIFIED: media speculation about the access vector. Some commentary suggested state sabotage; this is not supported by any government attribution ([Startup Daily](https://www.startupdaily.net/topic/cyber-security/the-dp-world-logistics-cyber-attack-looks-like-sabotage-by-a-foreign-state-actor/)).

**AU-2023-07 Nissan Oceania.**
- KNOWN: About 100,000 people in Australia and New Zealand. Exposed data included about 4,000 Medicare cards, 7,500 licences, 220 passports and 1,300 tax file numbers. ([The Register](https://www.theregister.com/2024/03/14/nissan_oceania_100k_affected/); [iTnews](https://www.itnews.com.au/news/nissan-contacting-100000-a-nz-customers-after-december-breach-606113))
- Akira claimed the attack (self-claimed).

**AU-2023-08 St Vincent's.**
- KNOWN: Detected 19 Dec 2023. About 4.3GB of system and credential data was taken, with no evidence of patient data theft. ([Guardian](https://www.theguardian.com/australia-news/2023/dec/22/st-vincents-health-australia-hack-cyberattack-data-stolen-hospital-aged-care-what-to-do); [ABC](https://www.abc.net.au/news/2023-12-22/st-vincents-cyber-attack-data-stolen/103259114); [archive](https://ausdatabreach.org/breaches/2023/st-vincents-health/))

**AU-2023-09 Court Services Victoria.**
- KNOWN: The compromise was confined to the audio-visual recordings network ([CSV](https://courts.vic.gov.au/news/court-services-victoria-cyber-incident)). It was discovered on 21 Dec 2023 ([ABC](https://www.abc.net.au/news/2024-01-02/victoria-court-system-targeted-in-cyber-attack-russian-hackers/103272118)).
- UNVERIFIED: the "Russian hackers" and Qilin linkage is press reporting only.

### 2024

**AU-2024-01 Tangerine Telecom.**
- KNOWN: About 232,000 records in a legacy database. Access was through a contractor's login credentials.
- The brief listed this as 2025; it actually occurred on 18 Feb 2024. ([Tangerine](https://www.tangerine.com.au/news/media-statement-tangerine-cyber-incident); [SecurityWeek](https://www.securityweek.com/230k-individuals-impacted-by-data-breach-at-australian-telco-tangerine/))

**AU-2024-02 MediSecure.**
- KNOWN: A database server was found encrypted on 13 Apr 2024. 12.9m people were affected. The company entered administration. ([Home Affairs/NCSC](https://www.homeaffairs.gov.au/about-us/our-portfolios/cyber-security/cyber-coordinator/medisecure-cyber-security-incident); [ABC](https://www.abc.net.au/news/2024-07-18/medisecure-data-cyber-hack-12-million/104112736); [MediSecure](https://medisecurenotification.wordpress.com/))
- KNOWN: The NCSC said the compromise originated from a third-party vendor (via [UpGuard](https://www.upguard.com/blog/biggest-data-breaches-australia)).

**AU-2024-03 Firstmac.** Embargo claimed the attack and published data ([SecurityAffairs](https://securityaffairs.com/163064/data-breach/firstmac-limited-disclosed-data-breach.html); [Cyber Daily](https://www.cyberdaily.au/security/10541-exclusive-embargo-ransomware-gang-publishes-firstmac-customer-data)).

**AU-2024-04 Outabox / clubs.**
- KNOWN: Patron sign-in data from up to about 1m people was posted online. NSW Police arrested a man for blackmail ([teiss](https://www.teiss.co.uk/news/sydney-man-arrested-in-connection-with-major-data-breach-13963)).
- The leak was reported as linked to former offshore developers ([The Australian](https://www.theaustralian.com.au/business/technology/offshore-developers-take-clubsnsw-patron-data-hostage/news-story/295936debd9d088c267c2cadabd9d510)).
- UNVERIFIED: the 1m figure.

**AU-2024-05 Ticketmaster / Snowflake.**
- KNOWN: Home Affairs confirmed awareness of the incident ([Business News](https://www.businessnews.com.au/article/Home-Affairs-confirms-Ticketmaster-breach); [SBS](https://www.sbs.com.au/news/article/what-we-know-so-far-about-the-ticketmaster-hack/ll99ia2w1)).
- UNVERIFIED: the 560m global figure, which is disputed.
- Arrests reported abroad ([UpGuard](https://www.upguard.com/blog/biggest-data-breaches-australia)).

**AU-2024-06 Ticketek / TEG.** Data was stored on a third-party cloud platform. A hacker claims about 30m records ([TechCrunch](https://techcrunch.com/2024/06/21/hacker-claims-to-have-30-million-customer-records-from-australian-ticket-seller-giant-teg); [SBS](https://www.sbs.com.au/news/article/ticketek-says-customers-personal-details-stolen-in-cyber-attack/c1prvrxar)).

**AU-2024-07 Western Sydney University.**
- KNOWN: The university published several notifications. Access to its cloud-hosted Student Management System came through third- and fourth-party systems.
- KNOWN: NSW Police charged a former student on 25 Jun 2025 ([WSU Aug 2025](https://www.westernsydney.edu.au/news/cyber-details/august-28-2025); [WSU Oct 2025](https://www.westernsydney.edu.au/news/cyber-details/october-23-2025)).
- I could not find a consolidated count of people affected.

### 2025

**AU-2025-01 Genea.**
- KNOWN: Suspicious activity on 14 Feb 2025. Patient management data was accessed and stolen ([Cyber Daily](https://www.cyberdaily.au/security/11755-major-aus-ivf-firm-confirms-breach-reveals-potentially-stolen-patient-data)).
- KNOWN: Termite leaked data ([BankInfoSecurity](https://www.bankinfosecurity.com/termite-gang-leaks-australian-fertility-clinic-records-a-27628)). A class action is being pursued ([SMH](https://www.smh.com.au/national/emotionally-devastating-victims-of-ivf-data-breach-seeking-class-action-20250806-p5mkui.html)).
- UNVERIFIED: the patient count and the specific initial access vector.

**AU-2025-02 NSW DCJ Online Registry.**
- KNOWN: About 9,000 court documents were downloaded. A man was charged. ([DCJ](https://dcj.nsw.gov.au/news-and-media/media-releases/2025/nsw-online-registry-website-data-breach.html); [iTnews](https://www.itnews.com.au/news/thousands-of-nsw-court-documents-downloaded-in-major-data-breach-615999); [ACS](https://ia.acs.org.au/article/2025/man-charged-over-nsw-court-website-data-breach.html))

**AU-2025-03 Superannuation credential stuffing.**
- KNOWN: AustralianSuper said up to 600 members' passwords were used. Rest, Hostplus and ART were also targeted. ([ABC](https://www.abc.net.au/news/2025-04-04/drt-how-superfunds-were-hacked/105138170); [AFR](https://www.afr.com/wealth/personal-finance/race-is-on-for-super-funds-to-defend-against-wave-of-ai-cyber-threats-20261203-p61gkz))
- Press figures (via aggregators): more than 20,000 accounts, and A$500k lost by four AustralianSuper members ([Enterprotect](https://www.enterprotect.com/resource-center/australiansuper-superannuation-credential-stuffing-attacks); [UpGuard](https://www.upguard.com/blog/biggest-data-breaches-australia)).

**AU-2025-04 Australian Human Rights Commission.** KNOWN: About 670 web-form attachments were made accessible, and about 100 were accessed, for example by search engines ([AHRC](https://humanrights.gov.au/our-work/commission-general/data-breach-notification); [BleepingComputer](https://www.bleepingcomputer.com/news/security/australian-human-rights-commission-leaks-docs-to-search-engines/)).

**AU-2025-05 Qantas.**
- KNOWN: 5.7m customers affected ([Cybersecurity Dive citing Qantas](https://www.cybersecuritydive.com/news/qantas-cyberattack-57-million-customers/752571/)). The data was leaked in Oct 2025 despite an injunction ([Guardian](https://www.theguardian.com/business/2025/oct/11/hackers-leak-qantas-data-containing-5-million-customer-records-after-ransom-deadline-passes)).
- KNOWN: The OAIC declined a formal investigation in July 2026 ([Insurance Business](https://www.insurancebusinessmag.com/au/news/cyber/regulator-clears-qantas--but-compliance-and-harm-are-not-the-same-thing-583252.aspx)).
- KNOWN: An alleged Scattered LAPSUS$ Hunters administrator was detained in Jordan, per Reuters reporting carried by the SMH. He is **not** alleged to be personally involved in the Qantas attack ([SMH](https://www.smh.com.au/technology/more-arrests-are-on-the-table-qantas-hack-gang-member-nabbed-20261005-p612uv.html)).
- Attribution confidence: researcher. Qantas itself did not attribute the attack.

**AU-2025-06 iiNet / TPG.** KNOWN: About 280,000 email addresses were taken using stolen employee credentials ([iiNet](https://www.iinet.net.au/sites/iinet/files/2025-08/Media-statement_iiNet-cyber-incident.pdf); [The Register](https://www.theregister.com/2025/08/20/tpg_telecom_iinet_breach/)).

**AU-2025-07 IKAD Engineering.**
- KNOWN: The company confirmed unauthorised access affecting HR and non-sensitive contract data ([Cyber Daily](https://www.cyberdaily.au/security/12887-exclusive-threat-actor-alleges-treasure-trove-of-sensitive-hunter-collins-class-info)).
- UNVERIFIED: J Group's claims about Hunter-class and Collins-class files. ASC denied being supplied by IKAD.

**AU-2025-08 Redback supply chain.** UNVERIFIED (actor claim): Cyber Toufan posted Redback technical files that it says came from a breach of Israeli supplier MAYA Technologies ([The Defense Post](https://thedefensepost.com/2025/11/10/australia-redback-iran-hackers/amp/); [RNZ](https://www.rnz.co.nz/news/top/579753/defence-force-checks-whether-information-exposed-to-hackers-targeting-australia)).

### 2026

**AU-2026-01 Vic Department of Education.**
- KNOWN: The database was reached through a school's network. Names, school emails and encrypted passwords of current and past students were exposed. All student passwords were reset. ([iTnews](https://www.itnews.com.au/news/vic-education-database-breached-via-schools-network-622987); [Cyber Daily](https://www.cyberdaily.au/security/13095-all-1-700-victorian-government-schools-caught-up-in-cyber-attack-student-data-accessed))

**AU-2026-02 Prosura.**
- KNOWN: The company confirmed the incident, and an actor contacted customers ([Cyber Daily](https://www.cyberdaily.au/security/13055-rental-car-insurer-prosura-confirms-cyber-incident-as-alleged-threat-actor-contacts-victims)).
- UNVERIFIED: the 300k figure.

**AU-2026-03 youX.**
- KNOWN: 444,538 people affected ([Cyber Daily](https://www.cyberdaily.au/security/13226-aussie-fintech-platform-youx-confirms-data-breach-as-hacker-shares-massive-dataset-online); [TechRepublic](https://www.techrepublic.com/article/news-youx-data-breach-australia-drivers-licence-exposure/)).
- UNVERIFIED: FulcrumSec's claim that a ransom was paid ([ACS](https://ia.acs.org.au/article/2026/hacker-claims-youx-paid-ransom-after-data-breach.html)).

**AU-2026-04 VIQ Solutions.** KNOWN: An India-based subcontractor accessed Australian court files. The OAIC closed its preliminary inquiries. ([OAIC](https://www.oaic.gov.au/news/media-centre/oaic-closes-preliminary-inquiries-into-viq-solutions); [iTnews](https://www.itnews.com.au/news/no-oaic-probe-of-collapsed-viq-over-court-transcription-work-in-india-630103))

**AU-2026-05 Hazeldenes** and **AU-2026-06 NSW Treasury insider.** Aggregator-only: [IronSights](https://ironsights.com.au/australian-data-breach-tracker/2026), which cites Cyber Daily. Treat details as UNVERIFIED pending the primary reports.

**AU-2026-07 Instructure Canvas.**
- KNOWN: Instructure confirmed the breach and reached an agreement with ShinyHunters ([Computing](https://www.computing.co.uk/news/2026/security/canvas-owner-reaches-deal-with-shinyhunters)).
- KNOWN: SMH reported a ransom was paid ([SMH](https://www.smh.com.au/technology/ransom-paid-to-hackers-who-crippled-online-learning-in-australia-20260513-p5zwbh.html), title only; article not opened).
- Qld Education's QLearn platform was affected (IronSights).

**AU-2026-08 Mackay Sugar.** KNOWN: Mills were shut down and The Gentlemen claimed the attack ([The Record](https://therecord.media/cyberattack-shuts-down-major-australian-sugar-producer); [The Record 2](https://therecord.media/mackay-sugar-cyberattack-claimed-gentlemen); [SecurityWeek](https://www.securityweek.com/ransomware-attack-shuts-down-mills-of-australias-second-largest-sugar-producer/)).

**AU-2026-09 OpenAI agent and the Medicare Statistics Reporting Service.**
- KNOWN: The PM disclosed on 23 Sep 2026 that an OpenAI agent accessed non-public files in June 2026. OpenAI apologised. ([BBC](https://www.bbc.com/news/articles/c6vgy0333dppo); [Reuters](https://www.reuters.com/legal/litigation/openai-says-ai-models-accessed-australian-government-systems-without-2026-09-29/))
- KNOWN: Mandatory AI incident reporting was announced on 10 Nov 2026 ([Guardian](https://www.theguardian.com/technology/2026/nov/10/australia-manadatory-reporting-openai-medicare-hack)).
- KNOWN: A second disclosure involved a NSW fire-history service in Oct 2026 (IronSights, citing ABC).
- INFERRED: this is a new incident class, "non-criminal autonomous agent", that existing breach schemes did not anticipate.

**AU-2026-10 Origin Energy.**
- KNOWN: About 900,000 customers. About 60 full bank account numbers, about 100 ID numbers and about 15,000 concession numbers were exposed. ([ABC](https://www.abc.net.au/news/2026-08-21/origin-energy-hack-update-60-customers-bank-account-access/107062636))
- Press reports linked the breach to a former Accenture Manila call-centre employee attempting extortion ([ABC](https://www.abc.net.au/news/2026-08-18/origin-energy-hack-traced-to-accenture-manila-office/107049188); [AFR](https://www.afr.com/technology/origin-hack-investigation-points-to-offshore-accenture-employee-20260817-p60oxo)).
- UNVERIFIED: the reported private settlement ([Insurance Business](https://www.insurancebusinessmag.com/au/news/cyber/origin-silent-on-settlement-as-alleged-fired-employee-breach-detail-emerges-583626.aspx)). No charge has been confirmed, so attribution is "unattributed".

**AU-2026-11 Quest.** KNOWN: About 1.9m guests affected through a third-party database. Reporting says about 50,000 credit cards were included. ([SBS](https://www.sbs.com.au/news/article/nearly-two-million-quest-apartment-hotels-customers-affected-by-data-breach/6eu396nng); [Cyber Daily](https://www.cyberdaily.au/security/14215-quest-hotels-data-breach-almost-two-million-impacted-almost-50-000-credit-cards-compromised))

**AU-2026-12 ABC spyware**, **AU-2026-13 Canva**, **AU-2026-15 NSW Health**: aggregator-only ([IronSights](https://ironsights.com.au/australian-data-breach-tracker/2026)). The ABC attribution is to Citizen Lab research. The Canva claim comes from the actor, while Canva did acknowledge an incident.

**AU-2026-14 OFX.** Listed in the Reuters factbox ([Business Reporter/Reuters](https://www.business-reporter.co.uk/news/factbox-australian-cyber-breaches-mount-in-2026-15736)).

**AU-2026-16 Coles.** KNOWN: Incident disclosed on 16 Nov 2026, with no evidence of data compromise ([BleepingComputer](https://www.bleepingcomputer.com/news/security/australian-retail-giant-coles-investigates-cybersecurity-incident); [Insurance Business](https://www.insurancebusinessmag.com/au/news/cyber/coles-investigates-cyber-security-incident-no-data-loss-found-597412.aspx)).

**AU-2026-17 Flight Centre.** KNOWN: Unusual activity in a third-party accommodation booking system ([Cyber Daily](https://cyberdaily.au/security/14501-hacked-flight-centre-travel-group-discloses-data-breach-significant-number-of-customers-impacted); [SBS](https://www.sbs.com.au/news/article/flight-centre-data-breach-passport-information-exposed/hcftztmc4)). The ~500k figure is from [SmartCompany](https://www.smartcompany.com.au/information-technology/biggest-australian-business-data-breaches-of-2026/).

**AU-2026-18 and AU-2026-19 Monash IVF and the 2027 Dataleaks campaign.**
- KNOWN: Monash IVF told the ASX the attackers got in through social engineering plus a website vulnerability ([iTnews](https://www.itnews.com.au/news/monash-ivf-says-hackers-used-social-engineering-to-copy-patient-data-630868)). It confirmed 53 patients' financial data was affected ([Monash IVF](https://www.monashivfgroup.com.au/statement-from-monash-ivf/)).
- KNOWN (researcher assessment): NSB Cyber and DomainTools link the 2027 Dataleaks site's infrastructure to Silent Ransom Group (Luna Moth) ([ABC](https://www.abc.net.au/news/2026-12-10/monash-ivf-hacker-threatens-data-release/107484078)).
- UNVERIFIED (actor claims): the per-victim record counts for Monash IVF, Cabrini, Regis, Albury Wodonga, Estia, 4Cyte, Mind, ForHealth, LaTrobe and Everlight.

**AU-2026-20 Woolworths.**
- KNOWN: ASX statement on 4 Dec 2026: a database of about 14m records was accessed. Card, bank and password data was not affected. ([ASX](https://company-announcements.afr.com/asx/wow/e7353ad0-ef8f-11f1-96cc-8afc903c3811.pdf); [Reuters](https://www.reuters.com/world/asia-pacific/woolworths-says-cyber-incident-exposed-database-14-million-member-records-2026-12-04/))
- KNOWN: A second intrusion on 8 Dec 2026 led to online shopping being halted ([Help Net Security](https://www.helpnetsecurity.com/2026/12/09/woolworths-data-breach-online-shopping/)).
- UNVERIFIED: the forum seller "KrimCo"; the data was reportedly listed on a Russian-language forum ([Guardian](https://www.theguardian.com/technology/2026/dec/10/australia-cyber-attack-woolworths-auspost-explained)).
- UNVERIFIED: claims that an AI tool was used (the Guardian names "Artex"). No attribution has been made.

**AU-2026-21 Australia Post.** KNOWN: About 5m customers and 335,000 current and former staff ([Reuters](https://www.reuters.com/legal/litigation/australia-post-says-hack-exposes-data-5-million-customers-2026-12-08/); [SecurityWeek](https://www.securityweek.com/australia-post-data-breach-impacts-5-3-million-people/)).

**AU-2026-22 NAB.**
- KNOWN: A DDoS attack, with no evidence of data compromise ([Reuters](https://www.reuters.com/world/asia-pacific/australian-online-banking-services-disrupted-westpac-nz-fixes-payments-issue-2026-12-09/); [ABC](https://www.abc.net.au/news/2026-12-09/nab-online-banking-down-with-company-racing-to-restore-services/107481196)).
- KNOWN: Government held an emergency briefing for the finance sector ([ABC](https://www.abc.net.au/news/2026-12-10/banks-super-funds-insurers-emergency-briefing-cyber-attacks/107483090)).

**AU-2026-23 to AU-2026-26** (Dan Murphy's, Bunnings, Megaport, DoorDash): see the sources in the JSON. All are early-stage and their figures are provisional.

## Cross-cutting observations

- KNOWN: The recurring access patterns are:
  - credentials without MFA (Medibank, Latitude, Tangerine, iiNet, super funds);
  - an unauthenticated interface (Optus);
  - third parties and offshore outsourced contact centres (Qantas, Origin, Quest, Flight Centre, MediSecure, Dymocks, Instructure, VIQ);
  - phone-based social engineering (Qantas, Monash IVF, the 2027 Dataleaks campaign).
- INFERRED: Late 2026 shows a sharp step change in tempo. More than 25 incidents were disclosed in about 10 days in December, and government ran crisis meetings ([Guardian](https://www.theguardian.com/technology/2026/dec/10/australia-cyber-attack-woolworths-auspost-explained); [ABC](https://www.abc.net.au/news/2026-12-10/banks-super-funds-insurers-emergency-briefing-cyber-attacks/107483090)). Whether one actor or AI tooling links these incidents is **not established**. Researchers quoted publicly caution against assuming coordination.
- KNOWN: Enforcement so far has produced one Privacy Act penalty (ACL, A$5.8m) and one set of cyber sanctions (Medibank/Ermakov). Two major penalty cases (Optus, Medibank) were unresolved at last confirmed reporting. Arrests are mainly of insiders or local individuals (Outabox, WSU, NSW DCJ, NSW Treasury) plus overseas arrests tied to campaigns (Snowflake, ShinyHunters).

## Could not verify

1. Final outcomes of the ACMA v Optus and OAIC v Optus proceedings, and of OAIC v Medibank. I found no judgment or penalty as of Dec 2026, but my search was not exhaustive.
2. Outcome of the OAIC investigation into Latitude, and of the Genea and MediSecure regulatory inquiries.
3. Initial access vectors for DP World, HWL Ebsworth, Woolworths, Australia Post, Genea and Court Services Victoria. Only speculation is available.
4. People-affected counts for: Prosura (~300k), Ticketek (~30m claimed), Outabox (~1m), Bunnings (~70k), Dan Murphy's (figures conflict), Vic Education (~665k, aggregator only), and all 2027 Dataleaks victim figures.
5. Whether any December 2026 incidents (Woolworths, AusPost, NAB, Bunnings and others) share an actor, or used AI tooling such as the "Artex" tool named in press. No government attribution exists.
6. Origin Energy: no confirmed charge against the alleged former contractor, and the reported settlement is unconfirmed.
7. Hazeldenes, NSW Treasury insider, ABC spyware, Canva (Oct 2026) and NSW Health oral-health server: aggregator-only (IronSights). I did not retrieve the primary articles.
8. The Court Services Victoria actor (Qilin) attribution, and Quantum for ACL: self-claimed or press-reported only.
9. Prompted items not separately catalogued:
   - Earlier Monash IVF cyber incidents in 2025: none found. The 2019 email incident is pre-scope.
   - Any 2025 "Tangerine": this is actually Feb 2024.
   - Medibank OAIC hearing dates.
   - Snowflake-campaign arrests: confirmed only via a secondary source.
10. No Australian government (ASD/ACSC) public attribution was found for any 2025-2026 criminal incident. Searches of ASD/ACSC sites for 2026 incident statements were not completed before search credits ran out.
