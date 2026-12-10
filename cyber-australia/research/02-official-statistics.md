# 02 — Official statistical record: Australian cyber threat time series

Compiled 10 December 2026. Machine-readable version: `../data/statistics.json`.

**Status key.** KNOWN means the figure was read in the primary document, through automated text extraction of the official page or PDF. SECONDARY means it comes from press or third-party analysis of the document. NOT FOUND means the figure was not located or the document could not be opened. Qualifiers such as "over" and "nearly" are kept as published. Values marked *derived* are my own arithmetic on published counts. They are not published figures.

**Tooling note.** Direct download from cyber.gov.au was blocked by the network proxy. Documents were read through web-fetch and scrape tools, which pass the page text to an extraction model. These are primary documents, but a few chart-only values could not be read. Before publication, spot-check any single number you intend to headline against the source.

---

## A. ASD / ACSC Annual Cyber Threat Report (financial years)

### A1. Core volume series

| FY | ReportCyber cybercrime reports | Frequency | Hotline calls | Incidents responded to | CI incidents | Status | Source |
|---|---|---|---|---|---|---|---|
| 2019-20 | 59,806 (prior yr 64,567) | 1 every 10 min | NOT FOUND | 2,266 | ~35% of incidents were in electricity, water, health, comms and education (not a CI definition) | KNOWN | [ACTR 2019-20 PDF](https://www.cyber.gov.au/sites/default/files/2023-03/ACSC-Annual-Cyber-Threat-Report-2019-20.pdf) |
| 2020-21 | over 67,500 (+~13%) | ~1 every 8 min | NOT FOUND | ~1,630 (-28%) | ~one quarter | KNOWN | [ACTR 2020-21 PDF](https://www.cyber.gov.au/sites/default/files/2023-03/ACSC%20Annual%20Cyber%20Threat%20Report%20-%202020-2021.pdf) |
| 2021-22 | over 76,000 (+~13%) | 1 every 7 min | more than 25,000 (69/day, +15%) | over 1,100 (-36%) | 95 (~8%) | KNOWN | [ACTR 2021-22](https://www.cyber.gov.au/about-us/reports-and-statistics/acsc-annual-cyber-threat-report-july-2021-june-2022) |
| 2022-23 | nearly 94,000 (+23%) | 1 every 6 min | over 33,000 (90/day, +32%) | over 1,100 | 143 reported by self-identified CI entities (up from 95) | KNOWN | [ACTR 2022-23](https://www.cyber.gov.au/about-us/reports-and-statistics/asd-cyber-threat-report) |
| 2023-24 | over 87,400 (-7%) | 1 every 6 min | over 36,700 (100/day, +12%) | 1,129 ("over 1,100") | 128 (11%, -10%) | KNOWN | [ACTR 2023-24](https://www.cyber.gov.au/about-us/view-all-content/reports-and-statistics/annual-cyber-threat-report-2023-2024), [PDF](https://www.cyber.gov.au/sites/default/files/2024-11/asd-cyber-threat-report-2024.pdf) |
| 2024-25 | over 84,700 (-3%) | 1 every 6 min | over 42,500 (116/day, +16%) | 1,253 ("over 1,200", +11%) | 13% (+2 pts; count not stated) | KNOWN | [ACTR 2024-25](https://www.cyber.gov.au/about-us/view-all-content/reports-and-statistics/annual-cyber-threat-report-2024-2025) |
| 2025-26 | over 82,000 (% change not stated) | 1 every 6 min | over 37,500 (102/day, -12%) | 1,524 ("over 1,500", +20%) | 154 (10%) | KNOWN | [ACTR 2025-26 Year in Review](https://www.cyber.gov.au/publication/annual-cyber-threat-report-2025-26/year-in-review), [CI factsheet](https://www.cyber.gov.au/sites/default/files/2026-10/2025-26%20ACTR_Factsheet_Critical%20Infrastructure.pdf) |

The FY2025-26 report was published on 26 October 2026.

### A2. Average self-reported cost of cybercrime per report (AUD)

| FY | Individual | Small business | Medium | Large | All business | Status | Source |
|---|---|---|---|---|---|---|---|
| 2019-20 | NOT FOUND | NOT FOUND | NOT FOUND | NOT FOUND | — | NOT FOUND | ACTR 2019-20 |
| 2020-21 | NOT FOUND | NOT FOUND | NOT FOUND | NOT FOUND | — | NOT FOUND | ACTR 2020-21 (instead gives total self-reported losses of "more than $33 billion" and BEC losses of ~$81.45m) |
| 2021-22 | NOT FOUND | over $39,000 | over $88,000 | over $62,000 | +14% | KNOWN | [ACTR 2021-22](https://www.cyber.gov.au/about-us/reports-and-statistics/acsc-annual-cyber-threat-report-july-2021-june-2022) |
| 2022-23 | NOT FOUND | $46,000 | $97,200 | $71,600 | +14% overall | KNOWN | [ACTR 2022-23](https://www.cyber.gov.au/about-us/reports-and-statistics/asd-cyber-threat-report) |
| 2023-24 | $30,700 (+17%) | $49,600 (+8%) | $62,800 (-35%) | $63,600 (-11%) | -8% | KNOWN | [ACTR 2023-24](https://www.cyber.gov.au/about-us/view-all-content/reports-and-statistics/annual-cyber-threat-report-2023-2024) |
| 2024-25 | $33,000 (+8%) | $56,600 (+14%) | $97,200 (+55%) | $202,700 (+219%) | $80,850 (+50%) | KNOWN | [ACTR 2024-25](https://www.cyber.gov.au/about-us/view-all-content/reports-and-statistics/annual-cyber-threat-report-2024-2025) |
| 2025-26 | $33,000 (no change) | $55,400 (no change) | $141,300 (+45%) | $148,100 (-27%) | $93,500 (+16%) | KNOWN | [ACTR 2025-26 YiR](https://www.cyber.gov.au/publication/annual-cyber-threat-report-2025-26/year-in-review) |

BEC self-reported losses: FY20-21 ~$81.45m. FY21-22 over $98m (1,514 successful BEC reports, average over $64,000). FY22-23 almost $80m (average over $39,000).

### A3. Top reported cybercrime types

| FY | Individuals | Businesses | Status | Source |
|---|---|---|---|---|
| 2019-20 | Fraud 39.86% (text; Fig 6 shows 39.68%), identity crime 32.4%, cyber abuse 22.15% (all reports) | — | KNOWN | ACTR 2019-20 |
| 2020-21 | Fraud ~23%, shopping ~17%, online banking ~12%, identity theft 7%, BEC 7% (all reports) | — | KNOWN | ACTR 2020-21 |
| 2021-22 | Online fraud ~27%, online shopping ~14%, online banking ~13% (all reports) | — | KNOWN | ACTR 2021-22 |
| 2022-23 | Identity fraud, online banking, online shopping (no %) | Email compromise, BEC fraud, online banking fraud (no %) | KNOWN | ACTR 2022-23 |
| 2023-24 | Identity fraud 26%, online shopping 15%, online banking 12% | Email compromise 20%, online banking fraud 13%, BEC fraud 13% | KNOWN | ACTR 2023-24 |
| 2024-25 | Identity fraud 30%, online shopping 13%, online banking 10% | Email compromise (no loss) 19%, BEC with loss 15%, identity fraud 11% | KNOWN | ACTR 2024-25 |
| 2025-26 | Identity fraud top (down 18%; no %) | No business % published | KNOWN | ACTR 2025-26 |

### A4. Ransomware, notifications, DDoS

| FY | Ransomware incidents | Share of incidents | Notifications to entities | DoS/DDoS incidents | Status | Source |
|---|---|---|---|---|---|---|
| 2019-20 | NOT FOUND (ransomware rated the highest threat) | — | NOT FOUND | NOT FOUND | — | ACTR 2019-20 |
| 2020-21 | ~160 (plus nearly 500 ReportCyber ransomware reports, +~15%) | — | NOT FOUND | NOT FOUND | KNOWN | ACTR 2020-21 |
| 2021-22 | 135 (plus 447 ReportCyber reports, -10%) | — | 148 entities notified of ransomware | not quantified | KNOWN | ACTR 2021-22 |
| 2022-23 | 118 | ~10% | 158 ransomware notifications; 7 CI notifications | 79 (more than double 29) | KNOWN | ACTR 2022-23 |
| 2023-24 | 121 | 11% | over 930 (over 90 to CI) | 53 (-15%) | KNOWN | ACTR 2023-24 |
| 2024-25 | 138 | ~11% | more than 1,700 (+83%); over 190 to CI (+111%) | more than 200 (+280%) | KNOWN | ACTR 2024-25 |
| 2025-26 | 139 (extensive ransomware incidents 16 → 24) | ~11% on average since FY21-22 | more than 4,400 (+~80%): over 2,200 individual notifications plus collective notifications to over 2,100 entities; 362 incidents found after proactive notification | more than 80 (-60%+); extensive DDoS compromises 1 → 7 | KNOWN | ACTR 2025-26 |

### A5. Top reporting sectors (share of incidents)

| FY | Top sectors | Status | Source |
|---|---|---|---|
| 2019-20 | Commonwealth, state and territory government 35.4% (n=803) | KNOWN | ACTR 2019-20 |
| 2021-22 | Health care and social assistance was the top non-government sector (no %) | KNOWN | ACTR 2021-22 |
| 2022-23 | Federal Govt 30.7%, State and local govt 12.9%, Professional, scientific and technical services 6.9% (rest not extracted) | KNOWN (partial) | ACTR 2022-23 |
| 2023-24 | Chart text could not be reliably paired with percentages. Health care became the top non-government sector. CI sectors: electricity, gas, water and waste 30%, education 17%, transport 15% | VERIFY | ACTR 2023-24 |
| 2024-25 | Federal 32, State/local 14, Finance and insurance 7, Health 6, Info media and telecoms 6, Professional services 6, Transport 5, Education 5, Construction 3, Retail 3 (%) | KNOWN | ACTR 2024-25 |
| 2025-26 | Federal 32, State/local 16, Health 7, Professional services 6, Finance 6, Info media and telecoms 5, Education 4, Manufacturing 4, Construction 3, Retail 3 (%). CI incidents: Finance 30%, Public admin and safety 21%, Electricity, gas, water and waste 17% | KNOWN | ACTR 2025-26 |

### A6. Headline judgements

- **2019-20:** COVID-19-themed phishing. Ransomware is the highest cybercrime threat. Emotet drove the October 2019 spike.
- **2020-21:** Pandemic-era exploitation. Ransomware combined with data theft ("double extortion"). Rapid exploitation of vulnerabilities. Supply-chain targeting.
- **2021-22:** Cyberspace is a battleground for states. Australia's wealth attracts criminals, and BEC is shifting to property settlements. Ransomware is the most destructive cybercrime. CI is increasingly targeted. Vulnerabilities are exploited rapidly.
- **2022-23:** State actors focus on CI. OT and IT are interconnected. Extortion is maximised through access brokers. Data breaches rose (150 incidents vs 81). One in five critical vulnerabilities was exploited within 48 hours.
- **2023-24:** State actors are pre-positioning in CI. AI is lowering the skill barrier. Ransomware and data-theft extortion are pervasive. BEC and fraud remain the top self-reported crimes.
- **2024-25:** Losses, ransomware and data-breach notifications all rose. Edge devices were involved in more than 120 incidents, 96% of them successful. Attackers succeeded in 95% of health-sector incidents (~52% across all sectors).
- **2025-26:** AI is "the defining force" in the threat landscape. Extensive compromises rose from 26 to 40. A 2008 vulnerability was successfully exploited. Data-breach incidents were 98 (+66%). The foreword says the line between state espionage, sabotage and crime is blurring.

---

## B. OAIC Notifiable Data Breaches (half-years)

| Period | Total | Malicious | Human error | System fault | Cyber incidents | Top 5 sectors (count) | Status | Source |
|---|---|---|---|---|---|---|---|---|
| Jan-Jun 2020 | 518 | 317 (61%) | 176 (34%) | 25 (5%) | 218 | Health 115; Finance 75; Education 44; Insurance 35; Legal/acct/mgmt 26 | KNOWN | [link](https://www.oaic.gov.au/privacy/notifiable-data-breaches/notifiable-data-breaches-publications/notifiable-data-breaches-report-januaryjune-2020) |
| Jul-Dec 2020 | 539 | 310 (58%) | 204 (38%) | 25 (5%) | 212 | Health 123; Finance 80; Education 40; Legal/acct/mgmt 38; Aus Govt 33 | KNOWN | [link](https://www.oaic.gov.au/privacy/notifiable-data-breaches/notifiable-data-breaches-publications/notifiable-data-breaches-report-julydecember-2020) |
| Jan-Jun 2021 | 446 | 289 (65%) | 134 (30%) | 23 (5%) | 192 | Health 85; Finance 57; Legal/acct/mgmt 35; Aus Govt 34; Insurance 34 | KNOWN | [link](https://www.oaic.gov.au/privacy/notifiable-data-breaches/notifiable-data-breaches-publications/notifiable-data-breaches-report-januaryjune-2021) |
| Jul-Dec 2021 | 464 | 256 (55%) | 190 (41%) | 18 (4%) | 173 | Health 83; Finance 56; Legal/acct/mgmt 51; Personal services 36; Insurance and Education 32 each | KNOWN | [link](https://www.oaic.gov.au/privacy/notifiable-data-breaches/notifiable-data-breaches-publications/notifiable-data-breaches-report-july-to-december-2021) |
| Jan-Jun 2022 | 396 | 250 (63%) | 131 (33%) | 15 (4%) | 162 | Health 79; Finance 52; Education 35; Legal/acct/mgmt 26; Recruitment 25 | KNOWN | [link](https://www.oaic.gov.au/privacy/notifiable-data-breaches/notifiable-data-breaches-publications/notifiable-data-breaches-report-january-to-june-2022) |
| Jul-Dec 2022 | 497 | 350 (70%) | 123 (25%) | 24 (5%) | 222 | Health 71; Finance 68; Insurance 42; Legal/acct/mgmt 37; Recruitment 35 | KNOWN | [link](https://www.oaic.gov.au/privacy/notifiable-data-breaches/notifiable-data-breaches-publications/notifiable-data-breaches-report-july-to-december-2022) |
| Jan-Jun 2023 | 409 | 288 (70%) | 107 (26%) | n/s (3%) | 172 | Health 63; Finance 54; Recruitment 33; Legal/acct/mgmt 26; Insurance 25 | KNOWN | [link](https://www.oaic.gov.au/privacy/notifiable-data-breaches/notifiable-data-breaches-publications/notifiable-data-breaches-report-january-to-june-2023) |
| Jul-Dec 2023 | 483 | 322 (67%) | 144 (30%) | 17 (4%) | 211 | Health 104; Finance 49; Insurance 45; Retail 39; Aus Govt 38 | KNOWN | [link](https://www.oaic.gov.au/privacy/notifiable-data-breaches/notifiable-data-breaches-publications/notifiable-data-breaches-report-july-to-december-2023) |
| Jan-Jun 2024 | 527 (later revised to 518) | 354 (*67% derived*) | 156 (30%) | *17 derived* | 201 | Health 102; Aus Govt 63; Finance 58; Education 44; Retail 29 | KNOWN | [link](https://www.oaic.gov.au/privacy/notifiable-data-breaches/notifiable-data-breaches-publications/notifiable-data-breaches-report-january-to-june-2024) |
| Jul-Dec 2024 | 595 | 404 (69%) | 170 (*~29% derived*) | *21 derived* | 247 | Health 121; Aus Govt 100; Finance 54; Legal/acct/mgmt 36; Retail 34 | KNOWN | [link](https://www.oaic.gov.au/privacy/notifiable-data-breaches/notifiable-data-breaches-publications/notifiable-data-breaches-report-july-to-december-2024) |
| Jan-Jun 2025 | 532 (-10%) | 308 (59%) | 193 (37%) | n/s (*31 derived*) | n/s | Health 18%, Finance 14%, Aus Govt 13% (shares only) | KNOWN | [OAIC blog](https://www.oaic.gov.au/news/blog/latest-notifiable-data-breach-statistics-for-january-to-june-2025) |
| Jul-Dec 2025 | 670 (OAIC later cites 662) | 405 | 194 | 35 | 253 | Health 128; Finance 83; Business/professional assoc. 72; Aus Govt 51; Personal services 47 (or 41) | SECONDARY (from the OAIC data.gov.au spreadsheet) | [Privacy 108](https://privacy108.com.au/insights/data-breach-reporting-july-december-2025/), [P. Clarke](https://www.peteraclarke.com.au/2026/07/13/privacy-commissioner-releases-report-on-data-breach-notifications-in-2025-no-surprises-an-all-time-high-and-those-are-just-the-data-breaches-reported/) |
| Jan-Jun 2026 | 667 | "leading cause" (no %) | n/s | n/s | n/s | Health 149; Education 85; Business/professional assoc. 79; Financial services 51; Personal services 51 | KNOWN | [OAIC release, 26 Oct 2026](https://www.oaic.gov.au/news/media-centre/large-scale-data-breaches-on-the-rise,-latest-oaic-statistics-reveal) |

**Calendar years.** 2024: 1,112. 2025: 1,205 (+8%), a record, with 716 malicious. Calendar-2025 top sectors: Health 225 (19%), Financial services 157, Aus Govt 118, Business/professional associations 103, Education 81, Legal/accounting/management 81. KNOWN, from the [OAIC release of 6 Jul 2026](https://www.oaic.gov.au/news/media-centre/data-breach-notifications-increase-to-all-time-high-in-2025,-new-ndb-stats-show).

### B2. Cyber incident sub-types (counts; % where only % published)

| Period | Phishing | Compromised credentials (unknown) | Ransomware | Hacking | Brute force | Malware |
|---|---|---|---|---|---|---|
| H1 2020 | 78 | 55 | 33 | 29 | 6% | 4% |
| H2 2020 | 25% | 25% | 17% | 14% | 8% | 7% |
| H1 2021 | 30% | 27% | 46 (24%) | 9% | 5% | 5% |
| H2 2021 | 55 | 48 | 40 | 8% | 5% | 3% |
| H1 2022 | 42 | 40 | 51 | 13 | 5 | 9 |
| H2 2022 | 52 | 59 | 64 | 17 | 21 | 9 |
| H1 2023 | 33 | 50 | 53 | 16 | 7 | 13 |
| H2 2023 | 59 | 57 | 57 (Table 4: 56) | 22 | 7 | 10 |
| H1 2024 | 63 | 49 | 49 | 14 | 16 | 10 |
| H2 2024 | 84 (chart 85) | 51 | 60 | 23 | 16 | 12 |
| H1 2025 to H1 2026 | NOT FOUND | NOT FOUND | NOT FOUND | NOT FOUND | NOT FOUND | NOT FOUND |

H2 2025 lists only these other sources: social engineering/impersonation 88, rogue insider 34, theft 30. Status: SECONDARY.

### B3. Personal information, size bands, timeliness

| Period | Contact / identity / financial (% of breaches) | Breaches >1M people | Identified within 30 days | OAIC notified within 30 days |
|---|---|---|---|---|
| H1 2020 | 84 / "over a third" / 37 | NOT FOUND | ~77% | 74% |
| H2 2020 | 91 / 45 / 40 | 4 | 75% | 78% |
| H1 2021 | 91 / 55 / 43 | 3 | 81% | 72% |
| H2 2021 | 85 / 40 / 39 | 1 | 80% | 72% (75% all incidents) |
| H1 2022 | 84 / 55 / 37 | 4 worldwide (1 of 1M-10M Australians) | 78% | 71% |
| H2 2022 | 88 / 60 / 41 | 5 | 77% | 71% |
| H1 2023 | 87 / 64 / 40 | 3 | 78% | 74% |
| H2 2023 | 88 / 63 / (health 41) | 2 | 64% within 10 days; 23% took over 30 days | 72% |
| H1 2024 | chart only | 1 (10M+) | n/s | n/s |
| H2 2024 | chart only | n/s | 66% | 52% within 10 days |
| H2 2025 (SECONDARY) | contact most common (537 instances); health 228 | 4 (3 of 1M-10M, 1 of 10M+) | 64.3% within 10 days | 21.0% within 10 days of identification |
| H1 2026 | contact and identity information most common | 11 (up from 4); 500k-1M: 3 (from 0); 100k-250k: 6 (from 3) | over half within 10 days | improved (no figure) |

---

## C. Scam and fraud losses (calendar years, combined dataset)

| Year | Combined losses | Reports | Scamwatch losses / reports | Status | Source |
|---|---|---|---|---|---|
| 2020 | $851m (record) | more than 444,000 | $176m / n/s | KNOWN | [ACCC release](https://www.accc.gov.au/media-release/scammers-capitalise-on-pandemic-as-australians-lose-record-851-million-to-scams) |
| 2021 | ~$1.76b measured; headline "over $2 billion" was an estimate adjusted for non-reporting | 566,648 | $323.7m / 286,622 | KNOWN | [Targeting Scams 2021](https://www.scamwatch.gov.au/system/files/Targeting%20scams%20-%20report%20of%20the%20ACCC%20on%20scams%20activity%202021.pdf) |
| 2022 | $3.1b ($3.15b in foreword); the peak | ~507,000 | n/s | KNOWN (as restated in the 2023 report) | [Targeting Scams 2023](https://www.scamwatch.gov.au/system/files/Targeting-scams-report-2023_0.pdf) |
| 2023 | $2.74b ($2,741.9m, -13%) | 601,803 (+18.5%) | $476.8m / 301,778 | KNOWN | same |
| 2024 | $2.03b (-25.9%) | 494,732 (-17.8%) | $318.8m / 249,448 | KNOWN (third-party-hosted copy of the NASC report) | [Targeting Scams 2024](https://www.indue.com.au/wp-content/uploads/2025/08/targeting-scams-report-2024.pdf) |
| 2025 | $2.18b (+7.8%) | 481,523 (274,577 with loss) | $334.8m (+5.0%) / 200,675 (-19.6%) | KNOWN | [Targeting Scams 2025](https://www.nasc.gov.au/system/files/targeting-scams-report-2025.pdf), [release 30 Mar 2026](https://www.accc.gov.au/media-release/continued-action-critical-to-combat-fraud-as-annual-scam-losses-exceed-2-billion) |
| 2026 Q1 | $248.3m (Scamwatch plus ReportCyber; **excludes banks**) | 60,657 | $76.7m (-17%) / 45,816 (-17.8%) | KNOWN | [ACCC release 5 Jun 2026](https://www.accc.gov.au/media-release/thousands-of-scam-websites-taken-down-as-online-scams-continue-to-cost-australians) |

Scamwatch H1 2025: $173.8m (corrected from $174.8m), up 26%, from 108,305 reports, down 24%. KNOWN, [ACCC 25 Aug 2025](https://www.accc.gov.au/media-release/national-anti-scam-centre-calls-for-continued-action-this-scams-awareness-week-as-scam-losses-trend-up-at-174m).

### C2. Combined losses by type ($m)

| Type | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|
| Investment | 328 | 701 | 1,500 | 1,300 | 945.0 | 837.7 |
| Payment redirection | 128 | 227 | 224.9 | 91.6 | 152.6* | 166.8 |
| Romance | 131 | 142 | 210.2 | 201.1 | 156.8 | 139.9 |
| Phishing | — | — | 157.6 | 137.4 | 84.5 | 97.6 |
| Remote access | — | 112 | 229.2 | 256.0 | 106.0 | 69.9 |
| Other | — | — | 784 | 755.9 | 582.3 | 872.1 |

\*In 2024 AFCX data newly identified payment redirection. On a like-for-like basis the rise was +9.0%.

### C3. Scamwatch losses by contact method ($m)

| Method | 2021 | 2023 | 2024 | 2025 |
|---|---|---|---|---|
| Phone | 100 | 116.0 | 107.2 | 72.5 |
| Email | 48 | 80.0 | 47.6 | 57.9 |
| Text | 10 | 26.9 | 14.0 | 17.98 |
| Social media | 56 | 93.5 | 69.5 | in "online" |
| Internet/online | 52 | 69.7 | 27.2 | 158.5 (online, incl. web, apps and social) |
| Mobile apps | — | 64.8 | 33.3 | in "online" |
| In person | — | 21.5 | 18.0 | 25.3 |

**IDCARE and AFCX (inputs to the 2025 combined figure).** KNOWN, Targeting Scams 2025.
- IDCARE: 47,589 reports and $535.8m in 2025, against 42,193 and $513.6m in 2024.
- AFCX: 202,943 reports and $842.3m in 2025, against 169,184 and $812.3m in 2024. The report warns against year-on-year comparison because bank membership disclosure changed.

---

## D. AIC Australian Cybercrime Survey (past-12-month victimisation, unadjusted %)

| Edition | n | Any | Identity crime | Online abuse | Malware | Fraud and scams | Ransomware | Data breach experienced | Status | Source |
|---|---|---|---|---|---|---|---|---|---|---|
| 2023 (SR43) | 13,887 | 47 | 20 | 27 | 22 | 8 | n/s | 34 (33.7) | KNOWN | [SR43](https://www.aic.gov.au/publications/sr/sr43) |
| 2024 (SR53) | 10,335 | 47.4 | 21.9 | 26.8 | 20.6 | 9.5 | 2.4 | 25.0 / 24.9 | KNOWN | [SR53](https://www.aic.gov.au/sites/default/files/2025-08/sr53_cybercrime_in_australia_2024.pdf) |
| 2025 (SR59) | 10,593 | 45.5 | 20.6 | 24.9 | 21.5 | 11.4 | 3.2 | 19.7 | KNOWN | [SR59](https://www.aic.gov.au/sites/default/files/2026-06/sr59_cybercrime_in_australia_2025.pdf) |

**Adjusted comparisons.** Each edition reweights the prior year, so these do not match the earlier editions' own figures.
- SR53, 2023 vs 2024: any 47.0 → 45.7; identity 20.4 → 20.6; abuse 27.5 → 25.9; malware 22.2 → 19.8; fraud 8.1 → 6.9.
- SR59, 2024 vs 2025: any 47.8 → 45.1; identity 22.1 → 20.4; abuse 27.1 → 24.6; malware 20.8 → 21.4; fraud 9.7 → 11.1; ransomware 2.5 → 3.1.

**Official reporting rates.** About one in 10 victims made an official report. Fraud and scams had the highest rate: 12.5% in 2024 and 13.7% in 2025.

**Not found.**
- The share of identity-misuse victims whose misuse followed a data-breach notification. It may be in Box 3 of SR53 or in the AIC "Identity crime and misuse" bulletins, such as [SB42](https://aic.gov.au/publications/sb/sb42).
- Any 2026 survey edition.

---

## E. Cost estimates

| Series | Period | Figure | Status | Source |
|---|---|---|---|---|
| IBM Cost of a Data Breach, Australia | 2024 report | A$4.26m (record); 266 days to identify and contain; +27% since 2020 | SECONDARY | [TechRepublic](https://www.techrepublic.com/article/ibm-data-breach-cost-report-australia/) |
| IBM Cost of a Data Breach, Australia | 2025 report | NOT FOUND (global release has no AU figure) | NOT FOUND | [AAP/PRN](https://www.aap.com.au/aapreleases/cision20250730ae39986) |
| IBM Cost of a Data Breach, Australia | 2026 report (31 Jul 2026) | A$4.22m; +38% since 2019; financial services A$6.31m; lifecycle over 200 days A$5.17m vs A$3.26m | SECONDARY | [IT Brief](https://itbrief.com.au/story/australia-breach-costs-hit-aud-4-22-million-ibm-says) |
| IBM Australia | 2020-2023 | NOT FOUND | NOT FOUND | — |
| ABS Personal Fraud | 2024-25 (released 12 Mar 2026) | Personal fraud 15% of people 15+. Card fraud 10% (2.3m people; 9.9% in 23-24, 8.7% in 22-23), $2.2b gross and $350m net loss. Scams 2.7% (596,600; 3.1% in 23-24, 2.5% in 22-23). Identity theft 1.0% (220,400; 1.2% in 23-24, 1.0% in 22-23) | KNOWN | [ABS](https://www.abs.gov.au/statistics/people/crime-and-justice/personal-fraud/2024-25) |
| ASD total self-reported cybercrime losses | FY2020-21 | more than $33 billion (unverified self-reports; not repeated in later reports) | KNOWN | ACTR 2020-21 |
| ABS Characteristics of Australian Business (cyber) | — | NOT FOUND (not reached) | NOT FOUND | — |

---

## Methodology caveats

1. **ASD incident counts.**
   - Counts are incidents ASD's ACSC *responded to*, not the national total.
   - The fall from FY19-20 (2,266) to FY21-22 (~1,100) reflects changes in reporting and triage, which ASD says do not indicate a lower threat.
   - In FY2025-26 ASD revised its incident categorisation, so severity categories do not align with earlier years.
   - DDoS swings, such as the +280% in FY24-25, are driven by individual campaigns.
2. **ASD cost-per-report series.**
   - The series starts in FY21-22 for business ("average loss") and FY23-24 for individuals.
   - Values are self-reported means and are skewed by outliers. The large-business figure fell 27% in FY25-26 after rising 219% in FY24-25.
   - FY19-20 and FY20-21 give no per-size averages. FY20-21 gives only an unverified total of "more than $33 billion".
3. **ASD cybercrime taxonomy.** The taxonomy changed after FY20-21, moving from fraud, identity crime and cyber abuse to identity fraud, online shopping and online banking. Business-specific shares start in FY23-24.
4. **ASD CI share.** The definition varies by year:
   - FY19-20: sector grouping.
   - FY20-21: "approximately one quarter".
   - FY22-23: entities self-identifying as CI.
   - Later years: % of incidents.
5. **OAIC.**
   - Narrative half-yearly reports ended with Jul-Dec 2024.
   - From 2025, data come from a dashboard, which was unavailable when checked, and a data.gov.au dataset, with short releases.
   - Sector categories changed in 2025: "Business/professional associations" and "Personal services" appear, so sector series break.
   - Totals are revised later: H1 2024 was 527, then 518. H2 2025 is 670 in secondary analyses, 662 in OAIC's H1 2026 release, and 673 implied by 1,205 − 532.
   - Size bands are "worldwide" vs "Australians" in some reports.
6. **Scams.**
   - The combined dataset's contributors changed over time. From 2023 it covers Scamwatch, ReportCyber, AFCX (banks), IDCARE and ASIC, with duplicates removed.
   - 2020-2021 were ACCC-era compilations.
   - The 2021 "over $2 billion" was an adjusted estimate; the measured figure was ~$1.8b.
   - AFCX coverage changes limit year-on-year comparison.
   - The 2025 contact-method taxonomy folds social media, apps and websites into "online".
   - The 2026 Q1 figure excludes banks.
7. **AIC.** Each edition reweights the prior year, so use like-for-like adjusted pairs for trends. 2023 values are rounded on the landing page.
8. **IBM.** These are vendor survey results reported in AUD by the press. Sample sizes and exchange-rate effects matter. They are not official statistics.

## Not found / verify list

- **ASD, all years:** an explicit FY25-26 percentage change in ReportCyber reports. It is not stated; 82,000 vs 84,700 is about −3%.
- **ASD FY19-20 and FY20-21:** hotline calls, cost per report and notification counts.
- **ASD FY23-24:** top-10 sector percentages. Chart text could not be paired; check Figure 2 in the PDF.
- **ASD FY22-23:** the remaining 7 top sectors, and the CI percentage share.
- **ASD FY25-26:** business top-cybercrime shares were not published. Verify the "overall average $38,130" figure that the extraction tool reported from the full PDF; it was not used.
- **OAIC H1 2025 to H1 2026:** cyber incident sub-types (phishing, credentials, ransomware and others).
- **OAIC H1 2025 and H1 2026:** system fault counts. H1 2026 also lacks malicious and human error percentages.
- **OAIC:** reconcile the H2 2025 total (670 / 662 / 673) against the data.gov.au dataset. The dashboard was "currently unavailable" when checked.
- **OAIC:** breach size bands above 1M for H1 2020 and H2 2024 (chart only).
- **Scams:** 2022 Scamwatch losses and reports, and 2020 report counts by contact. No Scamwatch 2026 year-to-date beyond Q1 was found; a Scams Awareness Week (Aug 2026) H1-2026 release may exist but was not located.
- **AIC:** the share of identity-crime victims whose misuse followed a breach notification. No 2026 edition was found.
- **IBM Australia:** 2020-2023 and 2025 AUD figures.
- **ABS:** Characteristics of Australian Business cyber-security statistics were not reached. The ABS Personal Fraud 2023-24 and 2022-23 total-fraud rates were not extracted.
- **Access limits:** the per-session web-fetch budget and the Firecrawl credits were exhausted during collection. Remaining gaps are due to this, not to confirmed absence.
