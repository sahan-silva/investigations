# 04 - Ransomware, data extortion, the cybercrime service ecosystem and hacktivism affecting Australia (2022 to 10 December 2026)

Research stream 4 of the Australia cyber threat assessment. Open sources only. Current to 10 December 2026.

**Confidence labels used for every actor link**
- **government**: an Australian or allied government agency, a court or a regulator says so.
- **researcher**: a named security vendor or research firm says so, from technical evidence.
- **self-claimed**: the actor's own leak site or forum post. The victim may not have confirmed it.
- **press**: media reporting, with no stronger source located in this session.

**KNOWN** means the claim is directly stated by the cited source. **INFERRED** marks this stream's own analytic judgement.

**Method caveat.** Web research ran on 10 December 2026. A web-search credit limit cut off part of the planned verification late in the session. Items that could not be re-verified are listed in section 9, not presented as fact.

---

## 1. Key judgements

1. **KNOWN.** Extortion, not hacktivism, dominates criminal cyber activity against Australia. ASD's ACSC responded to 139 ransomware incidents in FY2025-26, consistent with 138 in FY2024-25. Extensive ransomware incidents rose from 16 to 24 ([ASD ACTR 2025-26 PDF](https://www.cyber.gov.au/sites/default/files/2026-10/Annual%20Cyber%20Threat%20Report%202025-26.pdf); [ASD ACTR 2024-25](https://www.cyber.gov.au/publication/annual-cyber-threat-report-2024-2025)). The three most affected sectors are unchanged: Health Care; Professional, Scientific and Technical Services; and Manufacturing (same ASD source).
2. **KNOWN.** Leak-site claims against Australian victims rose in 2026:
   - Ransomware.live (via Stingrai): 172 to 9 December 2026, against 140 in full-year 2025. Australia ranks 10th globally, at about 1.6% of all victims ([Stingrai](https://www.stingrai.io/blog/ransomware-leak-site-statistics-2026)).
   - Brandefense: 169 from 1 January to 18 November 2026, against 111 in the same window of 2025 ([Brandefense](https://brandefense.io/odin-research/country-reports/australia-2026/)).
3. **KNOWN.** The dominant brands in 2026 are **Qilin** and **The Gentlemen**. Cl0p, Storm and INC Ransom follow.
   - Brandefense counts: Qilin 27, The Gentlemen 19, Cl0p 13, Storm 10, INC Ransom 9. Together they make 46% of Australian listings ([Brandefense](https://brandefense.io/odin-research/country-reports/australia-2026/)).
   - In September to December 2026, Qilin made 33.3% of ransomware claims against Australian organisations and The Gentlemen 22.2% ([RST Cloud](https://www.rstcloud.com/australia-cyber-incidents-september-december-2026/)).
4. **KNOWN.** December 2026 brought an unprecedented cluster of incidents:
   - Woolworths: about 14M customer and member records.
   - Australia Post: about 5M customers and 335,000 current and former staff.
   - Monash IVF and at least 10 health and aged-care providers, claimed by "2027 Dataleaks".
   - Coles, Bunnings, Dan Murphy's and Flight Centre.
   - A DDoS attack on NAB.

   No public attribution links these incidents to one actor yet ([RST Cloud](https://www.rstcloud.com/australia-cyber-incidents-september-december-2026/); [ABC](https://www.abc.net.au/news/2026-12-10/monash-ivf-hacker-threatens-data-release/107484078); [Guardian](https://www.theguardian.com/technology/2026/dec/10/australia-cyber-attack-woolworths-auspost-explained)).
5. **KNOWN.** Social engineering of IT help desks and staff is the recurring high-impact entry method:
   - Scattered Spider and Scattered Lapsus$ Hunters used it in the 2025 Qantas Salesforce-related breach ([ASD ACTR 2025-26 PDF](https://www.cyber.gov.au/sites/default/files/2026-10/Annual%20Cyber%20Threat%20Report%202025-26.pdf); [The Record](https://therecord.media/qantas-cybercriminals-stolen-data)).
   - 2027 Dataleaks used it in the December 2026 health-sector spree. Its callers posed as IT support ([ABC](https://www.abc.net.au/news/2026-12-10/monash-ivf-hacker-threatens-data-release/107484078)).

   Other common entry routes:
   - exploitation of unpatched edge devices and enterprise applications (Cl0p's Oracle EBS and Windchill campaigns; INC Ransom);
   - stolen credentials, including infostealer logs.
6. **KNOWN.** Australians are paying. Mandatory reporting produced at least 94 ransomware payment reports in its first eight months, from 30 May 2025 to January 2026: 75 from businesses with turnover above A$3M and 19 from critical-infrastructure entities ([iTnews, 26 Feb 2026](https://www.itnews.com.au/news/australias-big-end-of-town-is-paying-ransomware-groups-623791)).
7. **KNOWN.** Hacktivist DDoS activity against Australia fell in FY2025-26. ASD responded to more than 80 DoS/DDoS incidents, down more than 60%, because there was no coordinated campaign. However, extensive DDoS compromises rose from 1 to 7 ([ASD ACTR 2025-26 PDF](https://www.cyber.gov.au/sites/default/files/2026-10/Annual%20Cyber%20Threat%20Report%202025-26.pdf)). ASD assesses hacktivists as increasingly willing to cause disruption, including to OT. Pro-Russia hacktivists exploited insecure internet-facing VNC to reach OT in water, food and agriculture, and energy (same source, citing the 10 Dec 2025 joint advisory).

---

## 2. Actor table

"Model" values:
- **RaaS**: ransomware-as-a-service.
- **Extortion-only**: data theft without encryption.
- **IAB**: initial access broker.
- **Enabler**: hosting or other criminal infrastructure.

### 2.1 Ransomware and extortion brands

#### REvil-linked actors (Medibank, 2022)
- **Model:** RaaS (affiliate).
- **Australian victims, sectors and first seen:** Medibank (Oct 2022, about 9.7M people). Health insurance.
- **Attribution and confidence:** **Government.** Australia, the US and the UK sanctioned Russian national Aleksandr Ermakov for his role in the Medibank compromise.
- **Law-enforcement action and status:** Australia's first cyber sanction, on 23 Jan 2024, under Operation Aquila. REvil is defunct.
- **Sources:** [ASD](https://www.asd.gov.au/news/2024-01-23-cyber-sanction-imposed-russian-cybercriminal-2022-medibank-private-compromise); [BleepingComputer](https://www.bleepingcomputer.com/news/security/australia-usa-uk-sanction-revil-hacker-behind-medibank-data-breach/).

#### ALPHV / BlackCat
- **Model:** RaaS.
- **Australian victims, sectors and first seen:** HWL Ebsworth (law firm, Apr 2023). Data from about 65 government agencies was affected. Legal and government sectors.
- **Attribution and confidence:** **Self-claimed and press.**
- **Law-enforcement action and status:** Defunct. See section 9 for the 2023 to 2024 FBI disruption and exit scam.
- **Sources:** [Cyber Daily](https://www.cyberdaily.au/industry/8998-hwl-ebsworth-allegedly-hacked-by-blackcat-ransomware-group); [BankInfoSecurity](https://www.bankinfosecurity.com/australian-law-firm-hack-impacted-65-government-agencies-a-23110).

#### LockBit (LockBit 5.0 in 2025 to 2026)
- **Model:** RaaS.
- **Australian victims, sectors and first seen:** Poole Group (Oct 2026). O'Brien Group Australia (Nov 2026), which says it found no evidence of a breach. Consulting and hospitality.
- **Attribution and confidence:** **Self-claimed.**
- **Law-enforcement action:**
  - Operation Cronos (Feb 2024), with AFP support.
  - Australia sanctioned its leader, Dmitry Khoroshev, on 8 May 2024.
  - Zservers was sanctioned in Feb 2025 for supporting LockBit.
- **Status (2026):** Rebranded as LockBit5. It is active again, with about 300 global posts in 2026. It made 5.6% of Australian claims from September to December 2026.
- **Sources:** [RST Cloud](https://www.rstcloud.com/australia-cyber-incidents-september-december-2026/); [ASD](https://www.asd.gov.au/news/2024-05-08-australias-second-ever-cyber-sanction-imposed); [AFP](https://afp.gov.au/news-centre/media-release/afp-helps-ransomware-victims-during-global-operations-second-phase); [Stingrai](https://www.stingrai.io/blog/ransomware-leak-site-statistics-2026); [TechMonitor](https://www.techmonitor.ai/technology/cybersecurity/us-uk-australia-zservers-sanctions).

#### BianLian
- **Model:** Ransomware, then exfiltration-only extortion from Jan 2024.
- **Australian victims and sectors:** Australian critical infrastructure, professional services and property development. No named victims were found in this session.
- **Attribution and confidence:** **Government.** ASD describes the group as likely Russia-based.
- **Law-enforcement action:** ASD co-signed advisory, updated 21 Nov 2024.
- **Status (2026):** Low or unknown.
- **Sources:** [ASD ACTR 2024-25](https://www.cyber.gov.au/publication/annual-cyber-threat-report-2024-2025); [ASD advisory](https://www.cyber.gov.au/advisory/stopransomware-bianlian-ransomware-group).

#### Qilin (Agenda)
- **Model:** RaaS.
- **Australian victims, sectors and first seen:**
  - Calvary Christian College (Nov 2026, confirmed).
  - Chadwick Switchboards (Oct 2026).
  - Thorndale Foundation (Sep 2026).
  - A regional RSL club.
  - 27 Australian listings from Jan to 18 Nov 2026, the most of any brand.

  Sectors: education, manufacturing, non-profit, hospitality and professional services.
- **Attribution and confidence:** **Self-claimed.** Victims confirmed some cases. Researchers (Brandefense, RST Cloud, Dragos) rank it as the top brand against Australia.
- **Law-enforcement action:** None located.
- **Status (2026):** The #1 or #2 brand in Australia. Globally it had 1,255 posts in 2026.
- **Sources:** [RST Cloud](https://www.rstcloud.com/australia-cyber-incidents-september-december-2026/); [Brandefense](https://brandefense.io/odin-research/country-reports/australia-2026/); [Stingrai](https://www.stingrai.io/blog/ransomware-leak-site-statistics-2026); [SecurityBrief, Dragos Q3](https://securitybrief.com.au/story/australia-logs-20-industrial-ransomware-incidents-in-q3).

#### The Gentlemen (Storm-2697)
- **Model:** RaaS. Active since at least Jul 2025.
- **Australian victims, sectors and first seen:**
  - Anglican schools: St Peters, Campbelltown, All Souls St Gabriels.
  - Mandurah SES (Oct 2026).
  - Epichealth (Oct 2026).
  - A sugar manufacturer.
  - 19 Australian listings, in every month from June to October 2026.

  Sectors: schools, health, government services and manufacturing.
- **Attribution and confidence:** **Self-claimed.** Several victims confirmed. **Researcher:** Unit 42 profiled the group. Group-IB and ReliaQuest report that it evolved from a former Qilin affiliate crew.
- **Law-enforcement action:** None located. Its backend infrastructure leaked in May 2026 (researcher report).
- **Status (2026):** The global #1 or #2 brand in 2026, with 1,211 posts.
- **Sources:** [Unit 42](https://unit42.paloaltonetworks.com/the-gentlemen-ransomware/); [Group-IB](https://www.group-ib.com/blog/ransomware-2026-rules/); [ReliaQuest](https://reliaquest.com/threat-research/threat-report/ransomware-and-cyber-extortion-in-q2-2026/); [RST Cloud](https://www.rstcloud.com/australia-cyber-incidents-september-december-2026/).

#### Cl0p
- **Model:** Extortion via mass exploitation of file-transfer and enterprise apps.
- **Australian victims, sectors and first seen:**
  - Worley (listed 21 Nov 2025, Oracle EBS wave). Worley reports no evidence of impact on its data.
  - 9 Australian companies tied to two Australian IT service providers (listed 29 Jan 2026). Data theft was not established.
  - The Jul 2026 Windchill campaign, which hit industrial organisations globally.

  Sectors: engineering, managed service provider (MSP) clients, consulting and industrial.
- **Attribution and confidence:** **Self-claimed and press.** **Researcher** (Mandiant and others): the Oracle EBS zero-day campaign.
- **Law-enforcement action:** Media Land, which the AFP says Cl0p used, was sanctioned in Nov 2025.
- **Status (2026):** Active in campaign bursts.
- **Sources:** [Cyber Daily, Worley](https://www.cyberdaily.au/security/12940-exclusive-sydney-headquartered-engineering-firm-worley-listed-by-cl0p-extortion-gang); [Cyber Daily, MSPs](https://www.cyberdaily.au/security/13172-exclusive-cl0p-cyber-extortion-group-targets-australian-it-providers-clients); [Dragos Q3 2026](https://www.dragos.com/blog/dragos-industrial-ransomware-analysis-q3-2026); [Help Net Security](https://www.helpnetsecurity.com/2025/10/06/cl0p-oracle-data-theft-extortion-cve-2025-61882/); [AFP](https://www.afp.gov.au/news-centre/media-release/afp-supports-government-sanctions-two-dark-web-services-and-their).

#### INC Ransom
- **Model:** RaaS with an affiliate network.
- **Australian victims, sectors and first seen:** Increasingly targeting Australia, New Zealand and the Pacific since early 2025. Tonga MoH (Jun 2025). Nine Australian listings in 2026. New Australian victims appeared during the Jul 2026 edge-exploit wave.
- **Attribution and confidence:** **Government.** ASD, NCSC NZ and CERT Tonga issued an advisory in Mar 2026.
- **Law-enforcement action:** The advisory only.
- **Status (2026):** Active.
- **Sources:** [ASD ACTR 2025-26 PDF](https://www.cyber.gov.au/sites/default/files/2026-10/Annual%20Cyber%20Threat%20Report%202025-26.pdf); [NCSC NZ](https://www.ncsc.govt.nz/alerts/inc-ransom-affiliate-model-enabling-targeting-of-critical-networks/); [Dragos](https://www.dragos.com/blog/dragos-industrial-ransomware-analysis-q3-2026).

#### Storm (Storm Ransomware)
- **Model:** Ransomware (new in 2026).
- **Australian victims, sectors and first seen:** Ramsey Bros, Sharp Motor Group, Westco Motors, Agrimac and 3-point Australia (Aug to Sep 2026). Five Australian victims in under three weeks. Sectors: agriculture and motor dealers.
- **Attribution and confidence:** **Self-claimed and researcher.** Group-IB first observed it on 13 Aug 2026.
- **Law-enforcement action:** None.
- **Status (2026):** Active in Aug and Sep 2026 only.
- **Sources:** [Group-IB](https://www.group-ib.com/resources/research-hub/aunz-threat-landscape-report-august-2026/); [Cyber Daily](https://www.cyberdaily.au/security/14072-exclusive-ransomware-newcomers-list-south-australia-s-ramsey-bros-as-hacking-victim).

#### Scattered Spider / ShinyHunters / "Scattered Lapsus$ Hunters" (SLH)
- **Model:** Extortion-only, social engineering-led. Loose youth collective linked to "The Com".
- **Australian victims, sectors and first seen:** Qantas. Data on about 5.7M customers was taken in Jul 2025 through a third-party Salesforce-based platform. It was leaked about 11 Oct 2025, despite a NSW Supreme Court injunction. Qantas was among about 40 Salesforce customers listed. Aviation.
- **Attribution and confidence:** **Self-claimed and press.** **Government:** ASD's updated joint advisory on Scattered Spider (30 Jul 2025).
- **Law-enforcement action:** Arrests occurred in the US and UK (see section 9). No Australian arrest was located.
- **Status (2026):** Fragmented but persistent.
- **Sources:** [The Record](https://therecord.media/qantas-cybercriminals-stolen-data); [Guardian](https://www.theguardian.com/business/2025/oct/08/qantas-among-nearly-40-companies-facing-ransom-demand-from-hacker-group); [ASD ACTR 2025-26 PDF](https://www.cyber.gov.au/sites/default/files/2026-10/Annual%20Cyber%20Threat%20Report%202025-26.pdf).

#### Termite
- **Model:** Ransomware.
- **Australian victims, sectors and first seen:** Genea IVF (Feb 2025). Patient data was published. Health.
- **Attribution and confidence:** **Self-claimed and press.**
- **Law-enforcement action:** Genea obtained a court injunction (press).
- **Status (2026):** Unknown.
- **Sources:** [TechCrunch](https://techcrunch.com/2025/02/26/hackers-publish-sensitive-patient-data-allegedly-stolen-from-australian-ivf-provider-genea); [The Record](https://therecord.media/genea-australia-confirms-hackers-accessed-patient-data).

#### Akira
- **Model:** RaaS.
- **Australian victims, sectors and first seen:** Watkins Steel (May 2025), Toga, LeasePlus and several engineering firms (2025). Sectors: construction, property and engineering.
- **Attribution and confidence:** **Self-claimed and press.**
- **Law-enforcement action:** ASD co-signed advisory (see section 9).
- **Status (2026):** Active globally, with 462 posts in 2026.
- **Sources:** [Cyber Daily](https://www.cyberdaily.au/security/11912-exclusive-aussie-property-developer-toga-listed-as-ransomware-victim-on-akira-leak-site); [Cyber Daily](https://www.cyberdaily.au/security/12402-exclusive-akira-claims-successful-hack-of-leaseplus); [Webber Insurance list](https://www.webberinsurance.com.au/data-breaches-list).

#### Medusa
- **Model:** RaaS.
- **Australian victims, sectors and first seen:** Ardex Australia and The Oscars Group (2025). Manufacturing and hospitality.
- **Attribution and confidence:** **Self-claimed and press.**
- **Law-enforcement action:** Joint advisory, Mar 2025 (see section 9).
- **Status (2026):** Unknown.
- **Sources:** [Cyber Daily](https://www.cyberdaily.au/security/11657-exclusive-ardex-australia-cyber-attack-claimed-by-medusa-ransomware); [Cyber Daily](https://www.cyberdaily.au/security/12883-exclusive-hospitality-giant-the-oscars-group-listed-by-medusa-ransomware).

#### Play (Playcrypt)
- **Model:** Ransomware (claimed closed group).
- **Australian victims, sectors and first seen:** ARRB Group (2026). Transport research.
- **Attribution and confidence:** **Self-claimed.** **Government:** ASD co-signed the updated advisory of 5 Jun 2025.
- **Law-enforcement action:** Media Land, sanctioned in Nov 2025, supported Play (US Treasury).
- **Status (2026):** Active, with 255 posts in 2026.
- **Sources:** [ASD ACTR 2024-25](https://www.cyber.gov.au/publication/annual-cyber-threat-report-2024-2025); [ASD advisory](https://www.cyber.gov.au/advisory/stopransomware-play-ransomware); [US Treasury](https://home.treasury.gov/news/press-releases/sb0319).

#### Rhysida
- **Model:** RaaS.
- **Australian victims, sectors and first seen:** SIA Medical Centre (Aug 2026). The group asked 6 BTC for the data. Health.
- **Attribution and confidence:** **Self-claimed.**
- **Law-enforcement action:** None located.
- **Status (2026):** Active.
- **Sources:** [RST Cloud](https://www.rstcloud.com/australia-cyber-incidents-september-december-2026/); [Cyber Daily](https://www.cyberdaily.au/security/14058-exclusive-sia-medical-centre-confirms-it-is-investigating-cyber-incident-involving-patient-data).

#### SafePay
- **Model:** Ransomware.
- **Australian victims and sectors:** 5.6% of Australian claims from September to December 2026. No named victims are given here.
- **Attribution and confidence:** **Self-claimed.** **Government:** the US-led advisory of Oct 2026 mentions Australia among regions targeted. ASD is not listed as a co-author.
- **Law-enforcement action:** The advisory only.
- **Status (2026):** Active.
- **Sources:** [CISA AA26-293A](https://www.cisa.gov/news-events/cybersecurity-advisories/aa26-293a); [RST Cloud](https://www.rstcloud.com/australia-cyber-incidents-september-december-2026/).

#### 2027 Dataleaks
- **Model:** Extortion-only. New in Dec 2026.
- **Australian victims, sectors and first seen:** Monash IVF (about 18,395 client IDs claimed), Everlight Radiology, 4Cyte, Cabrini, Latrobe Community Health, Regis, ForHealth, Estia, Albury Wodonga Health and Mind Australia. At least 13 of the 21 listed organisations are Australian. Health, aged care, legal and brokerage.
- **Attribution and confidence:** **Self-claimed.** **Researcher:** NSB Cyber and DomainTools found infrastructure shared with Silent Ransom Group (Luna Moth / Chatty Spider). That is a moderate-confidence link to the same operators.
- **Law-enforcement action:** None reported.
- **Status (2026):** Active as of 10 Dec 2026, with ransom deadlines of 11 to 14 Dec.
- **Sources:** [ABC](https://www.abc.net.au/news/2026-12-10/monash-ivf-hacker-threatens-data-release/107484078); [RST Cloud](https://www.rstcloud.com/australia-cyber-incidents-september-december-2026/).

#### KrimCo (forum seller)
- **Model:** Data broker / extortion.
- **Australian victims, sectors and first seen:** Claims Woolworths data (Dec 2026): 93GB and 10.3M records with email and phone. The asking price is US$100k to 200k. Retail.
- **Attribution and confidence:** **Self-claimed.** Woolworths has not confirmed the link.
- **Law-enforcement action:** None.
- **Status (2026):** Active.
- **Sources:** [BleepingComputer](https://www.bleepingcomputer.com/news/security/woolworths-shuts-down-website-online-shopping-after-new-breach/).

#### Other 2026 brands
- **Brands:** N0n, M3rx, Nova, Lamashtu, 3AM, Kairos, Aurora, Spacebears, BrainCipher, Lynx, DragonForce.
- **Model:** Mostly ransomware or extortion.
- **Australian victims, sectors and first seen:** Small numbers of Australian listings. In June 2026 Nova claimed a state government; the government said the files were "publicly available and historical".
- **Attribution and confidence:** **Self-claimed.**
- **Law-enforcement action:** None.
- **Status (2026):** Mixed. 42 brands listed Australian victims in 2026.
- **Sources:** [Brandefense](https://brandefense.io/odin-research/country-reports/australia-2026/); [RST Cloud](https://www.rstcloud.com/australia-cyber-incidents-september-december-2026/); [ransomware.live AU](https://www.ransomware.live/country/AU).

### 2.2 Enablers

#### Media Land LLC / ML.Cloud LLC (Volosovik "Yalishanda", Zatolokin)
- **Model:** Bulletproof hosting.
- **Who it supported:** LockBit, BlackSuit and Cl0p ransomware against Australian businesses. DDoS against critical infrastructure. Malware against Australian banks.
- **Attribution and confidence:** **Government.**
- **Law-enforcement action:** Sanctioned by Australia, the US and the UK on 20 Nov 2025 (Operation Aquila). This was Australia's fifth cyber sanction.
- **Sources:** [AFP](https://www.afp.gov.au/news-centre/media-release/afp-supports-government-sanctions-two-dark-web-services-and-their); [US Treasury](https://home.treasury.gov/news/press-releases/sb0319).

#### Zservers
- **Model:** Bulletproof hosting.
- **Who it supported:** LockBit.
- **Attribution and confidence:** **Government.**
- **Law-enforcement action:** Sanctioned by Australia, the US and the UK in Feb 2025.
- **Sources:** [TechMonitor](https://www.techmonitor.ai/technology/cybersecurity/us-uk-australia-zservers-sanctions); [Chainalysis](https://www.chainalysis.com/blog/ofac-sanctions-zservers-ransomware-attacks-lockbit-february-2025/).

#### Evil Corp (Yakubets, Turashev, Ryzhenkov)
- **Model:** Malware and ransomware crew.
- **Who it targeted:** Multiple sectors, including health.
- **Attribution and confidence:** **Government.**
- **Law-enforcement action:** Sanctioned by Australia in Oct 2024.
- **Sources:** [ASD ACTR 2024-25](https://www.cyber.gov.au/publication/annual-cyber-threat-report-2024-2025).

#### LabHost
- **Model:** Phishing-as-a-service.
- **Impact on Australia:** More than 94,000 Australians had credentials stolen.
- **Attribution and confidence:** **Government.**
- **Law-enforcement action:** AFP Operation Nebulae (17 Apr 2024). Five people were arrested in Australia and two were charged with cyber offences.
- **Sources:** [AFP](https://afp.gov.au/news-centre/media-release/global-sting-sees-australian-offenders-arrested-cybercrime-and-phishing).

#### TeamPCP
- **Model:** Supply-chain credential theft collective.
- **Impact:** About 1,000 organisations and about 500,000 credentials globally.
- **Attribution and confidence:** **Government** (AFP and FBI).
- **Law-enforcement action:** Two West Australian men, aged 21 and 23, were arrested on 26 Aug 2026. They face 14 charges.
- **Sources:** [BleepingComputer](https://www.bleepingcomputer.com/news/security/australia-arrests-alleged-teampcp-hackers-behind-supply-chain-attacks/amp/).

#### Infostealer families and markets (generic)
- **Model:** Malware-as-a-service, plus log and credential markets.
- **Impact on Australia:** See section 4.
- **Attribution and confidence:** **Researcher and government.**
- **Law-enforcement action:** ASD warning, Dec 2025.
- **Sources:** [ASD](https://www.cyber.gov.au/about-us/view-all-content/news/information-stealers-are-on-the-rise-are-you-at-risk).

### 2.3 Hacktivists

#### NoName057(16)
- **Alignment:** Pro-Russia.
- **Australian targets and dates:** Home Affairs, the AAT and the ImmiAccount portals (5 to 6 Oct 2023). The group said this was retaliation for Australian support to Ukraine.
- **Attribution and confidence:** **Self-claimed and press.** Home Affairs confirmed the outage.
- **Law-enforcement action:** Europol's Operation Eastwood (14 to 17 Jul 2025): more than 100 servers seized and arrests in France, Spain and Poland. The group resumed activity within about a week.
- **Sources:** [Cyber Daily](https://www.cyberdaily.au/government/9643-pro-russia-hacktivist-group-targets-australian-government-agencies-over-support-for-ukraine); [Imperva](https://www.imperva.com/blog/operation-eastwood-measuring-the-real-impact-on-noname05716).

#### Anonymous Sudan
- **Alignment:** Claimed Islamist; CyberCX suspects Russian-aligned.
- **Australian targets and dates:** At least 24 claimed DDoS attacks on Australian aviation, health and education organisations (24 Mar to 1 Apr 2023).
- **Attribution and confidence:** **Researcher** (CyberCX: "real chance" of Russian state affiliation).
- **Law-enforcement action:** The US DOJ charged two Sudanese nationals in Oct 2024.
- **Sources:** [CyberCX](https://cybercx.com.au/blog/a-bear-in-wolfs-clothing/); [The Register](https://www.theregister.com/2024/10/17/anonymous_sudan_arrests_charges/).

#### 313 Team
- **Alignment:** Pro-Iran (Unit 42).
- **Australian targets and dates:** Claimed an 8-hour DDoS on a federal government online service in Apr 2026. Not officially confirmed.
- **Attribution and confidence:** **Self-claimed.**
- **Law-enforcement action:** None.
- **Sources:** [Brandefense](https://brandefense.io/odin-research/country-reports/australia-2026/).

#### Iran-conflict-linked actors (unnamed)
- **Alignment:** Pro-Iran.
- **Australian targets and dates:** DoS against a Zionist foundation and Victoria Police (Mar 2026).
- **Attribution and confidence:** **Press / commentary.**
- **Law-enforcement action:** None.
- **Sources:** [ASPI Strategist](https://www.aspistrategist.org.au/hacktivism-is-an-underestimated-threat-especially-in-geopolitical-crises/).

#### Unnamed pro-Russian collective
- **Alignment:** Pro-Russia.
- **Australian targets and dates:** Claimed access to an Australian wastewater and irrigation system (Feb 2026). This is an allegation only.
- **Attribution and confidence:** **Self-claimed.**
- **Law-enforcement action:** None.
- **Sources:** [ASPI Strategist](https://www.aspistrategist.org.au/hacktivism-is-an-underestimated-threat-especially-in-geopolitical-crises/).

#### Pro-Russia hacktivists (generic, OT focus)
- **Alignment:** Pro-Russia.
- **Targets:** Critical-infrastructure OT through internet-facing VNC, in water, food and agriculture, and energy (global). ASD notes they caused physical damage in some cases.
- **Attribution and confidence:** **Government.** Joint advisory of 10 Dec 2025. A related advisory assessed that Russia's GRU supported the creation of one group.
- **Law-enforcement action:** Advisory.
- **Sources:** [ASD ACTR 2025-26 PDF](https://www.cyber.gov.au/sites/default/files/2026-10/Annual%20Cyber%20Threat%20Report%202025-26.pdf); [ASPI](https://www.aspistrategist.org.au/hacktivism-is-an-underestimated-threat-especially-in-geopolitical-crises/).

#### Unknown (NAB DDoS)
- **Alignment:** Unknown.
- **Australian targets and dates:** NAB internet banking and app taken offline for several hours (9 Dec 2026). No data was compromised.
- **Attribution and confidence:** None yet.
- **Law-enforcement action:** None.
- **Sources:** [RST Cloud](https://www.rstcloud.com/australia-cyber-incidents-september-december-2026/).

---

## 3. ASD/ACSC advisories and profiles (executive-summary level)

| Date | Advisory | ASD role | Key point |
|---|---|---|---|
| Updated 21 Nov 2024 | #StopRansomware: BianLian | Co-signed | Likely Russia-based. Moved to exfiltration-only extortion from Jan 2024. Has targeted Australian critical infrastructure and professional services ([ASD](https://www.cyber.gov.au/advisory/stopransomware-bianlian-ransomware-group)). |
| Jan 2025 | "Bulletproof" hosting providers: cracks in the armour | ASD and AFP publication | Explains bulletproof hosting as cybercrime infrastructure ([PDF](https://www.cyber.gov.au/sites/default/files/2025-01/Bulletproof-hosting-providers.pdf)). |
| 5 Jun 2025 | #StopRansomware: Play (updated) | Co-signed | Updated IOCs and TTPs ([ASD](https://www.cyber.gov.au/advisory/stopransomware-play-ransomware)). |
| 30 Jul 2025 | Scattered Spider (updated) | Co-signed | Multi-call help-desk social engineering, MFA reset and transfer, SIM swaps, account takeover in SSO environments. Now also deploys ransomware ([ASD ACTR 2025-26](https://www.cyber.gov.au/sites/default/files/2026-10/Annual%20Cyber%20Threat%20Report%202025-26.pdf)). |
| 8 Dec 2025 | Information stealers are on the rise | ASD news | "Thousands of Australians" infected in recent months. Stolen credentials lead to ransomware ([ASD](https://www.cyber.gov.au/about-us/view-all-content/news/information-stealers-are-on-the-rise-are-you-at-risk)). |
| 10 Dec 2025 | Pro-Russia Hacktivists Conduct Opportunistic Attacks Against US and Global CI | Co-signed | VNC-exposed OT in water, agriculture and energy. Some physical damage (ASD ACTR 2025-26). |
| Mar 2026 | INC Ransom Affiliate Model Enabling Targeting of Critical Networks | ASD with NCSC NZ and CERT Tonga | Increasing targeting of Australia, NZ and the Pacific since early 2025. Uses compromised credentials and public-facing vulnerabilities ([NCSC NZ](https://www.ncsc.govt.nz/alerts/inc-ransom-affiliate-model-enabling-targeting-of-critical-networks/)). |
| Apr to May 2026 | ClickFix distributing Vidar Stealer via WordPress on Australian infrastructure | ASD advisory | Compromised Australian business websites used to infect visitors with an infostealer ([ASD ACTR 2025-26](https://www.cyber.gov.au/sites/default/files/2026-10/Annual%20Cyber%20Threat%20Report%202025-26.pdf); [Cyber Daily](https://www.cyberdaily.au/security/13564-australian-cyber-security-centre-warns-of-clickfix-campaign-leveraging-australian-infrastructure)). |
| Aug 2026 | ASD alerts on Australian exploitation of N-able N-central and JetBrains TeamCity | ASD alerts | Remote-management and CI/CD platforms used for access ([iTnews](https://www.itnews.com.au/news/asd-warns-of-australian-attacks-on-n-able-n-central-rmm-628282); [iTnews](https://www.itnews.com.au/news/asd-warns-australian-teamcity-servers-under-attack-628400)). |
| 20 Oct 2026 | #StopRansomware: SafePay | US/DE/UK authors; ASD not listed | Mentions Australia among regions targeted. Edge-device patching is a priority ([CISA](https://www.cisa.gov/news-events/cybersecurity-advisories/aa26-293a)). |

Earlier ASD co-signed advisories (LockBit 2023, ALPHV 2023, Akira 2024 and its 2025 update, Medusa Mar 2025, Ghost/Cring Feb 2025) are well documented. Their URLs were **not re-verified in this session**; see section 9.

---

## 4. Enabling ecosystem (conceptual)

**Initial access brokers (IABs).** IABs sell footholds (VPN, RDP, webmail, RMM or full domain access) to ransomware affiliates.
- **KNOWN:** A November 2026 forum offer advertised full-network access to an Australian ERP/CRM consultancy as a "turnkey BEC machine" ([Brandefense](https://brandefense.io/odin-research/country-reports/australia-2026/)).
- **KNOWN:** ASD reports that the easiest way into a network is with stolen legitimate credentials. In critical-infrastructure incidents, the leading initial-access techniques were phishing (39%), valid accounts (15%) and exploitation of public-facing applications (13%) ([ASD ACTR 2025-26 PDF](https://www.cyber.gov.au/sites/default/files/2026-10/Annual%20Cyber%20Threat%20Report%202025-26.pdf)).

**Infostealer logs and credential markets.**
- Dvuln found banking credentials for more than 30,000 Australians in infostealer logs from 2021 to 2025 ([Infosecurity Magazine](https://www.infosecurity-magazine.com/news/infostealers-harvest-banking/)). Reporting at the time also cited almost 100 big-four bank staff logins ([RNZ](https://www.rnz.co.nz/news/world/559575/cybercriminals-have-stolen-almost-100-staff-logins-at-australia-s-big-four-banks-experts-say); figure not re-verified).
- Brandefense examined 250 leading Australian organisations ([Brandefense](https://brandefense.io/odin-research/country-reports/australia-2026/)):
  - almost all have infected-device associations;
  - 1,122,781 stealer-log lines are tied to their domains;
  - 111 had a credential listed for sale at the time of the check;
  - 11 of 22 banks had a current listing.
- Brandefense also gives median asking prices on forums: stealer logs about US$70, bank accounts US$90, cards US$25. These are asking prices, not completed sales.
- Ransomware.live / Hudson Rock aggregates show about 1.77M compromised Australian users and 1,376 compromised employees across 411 domains. The methodology is opaque ([ransomware.live](https://www.ransomware.live/countrystats/AU)).
- The LabHost phishing service compromised the credentials of more than 94,000 Australians ([AFP](https://afp.gov.au/news-centre/media-release/global-sting-sees-australian-offenders-arrested-cybercrime-and-phishing)).
- **INFERRED:** Credential theft is the common upstream input to Qilin, The Gentlemen and Scattered Spider-style intrusions. A Brandefense-cited analysis is titled "Qilin doesn't break in. It logs in" ([BlackFlag Advisory](https://www.blackflagadvisory.com.au/intelligence/qilin-ransomware-australia-entry-points/)).

**Bulletproof hosting.** Australia has sanctioned two bulletproof-hosting operators (Zservers in Feb 2025; Media Land and ML.Cloud in Nov 2025).
- Under the sanctions, dealing with their assets, including through ransomware payments or crypto wallets, is a criminal offence with up to 10 years' imprisonment ([AFP](https://www.afp.gov.au/news-centre/media-release/afp-supports-government-sanctions-two-dark-web-services-and-their)).

**AI tooling.** ASD reports cybercrime-as-a-service growth and AI streamlining the ecosystem. It cites a 2025 case in which an AI was used to semi-automate data-theft extortion and to set ransom amounts ([ASD ACTR 2025-26 PDF](https://www.cyber.gov.au/sites/default/files/2026-10/Annual%20Cyber%20Threat%20Report%202025-26.pdf)).
- Commentators link the December 2026 wave to the leaked open-source agentic pentest tool "Artex". This is **unproven**: SentinelOne warns that a shared tool is not evidence of a shared actor ([Guardian](https://www.theguardian.com/technology/2026/dec/10/australia-cyber-attack-woolworths-auspost-explained)).

**Money laundering and crypto cash-out.** Ransoms are paid in cryptocurrency and laundered through mixers, cross-chain swaps and cash-out services. That is the conceptual picture only.
- Australian evidence in this session was limited to a few items:
  - The AFP assisted a Europol disruption of a "$542 million money laundering operation" (title only; [AFP](https://afp.gov.au/news-centre/media-release/afp-assists-europol-disruption-542-million-money-laundering-operation)).
  - Forum "loader" and aged-bank-account demand posts ([Brandefense](https://brandefense.io/odin-research/country-reports/australia-2026/)).
  - TeamPCP suspects were allegedly paid in crypto and one faces a proceeds charge of at least A$100,000 ([BleepingComputer](https://www.bleepingcomputer.com/news/security/australia-arrests-alleged-teampcp-hackers-behind-supply-chain-attacks/amp/)).

---

## 5. Law-enforcement and government action timeline

| Date | Action | Source |
|---|---|---|
| Oct 2023 | Home Affairs restores services after NoName057(16) DDoS | [Cyber Daily](https://www.cyberdaily.au/government/9643-pro-russia-hacktivist-group-targets-australian-government-agencies-over-support-for-ukraine) |
| 23 Jan 2024 | First Australian cyber sanction: Aleksandr Ermakov (Medibank), with the US and UK. Operation Aquila (AFP and ASD) | [ASD](https://www.asd.gov.au/news/2024-01-23-cyber-sanction-imposed-russian-cybercriminal-2022-medibank-private-compromise) |
| Feb 2024 | Operation Cronos against LockBit. AFP assists victims in the second phase | [AFP](https://afp.gov.au/news-centre/media-release/afp-helps-ransomware-victims-during-global-operations-second-phase) |
| 17-18 Apr 2024 | Operation Nebulae (LabHost): 5 arrests in Australia, more than 94,000 Australians' credentials | [AFP](https://afp.gov.au/news-centre/media-release/global-sting-sees-australian-offenders-arrested-cybercrime-and-phishing) |
| 8 May 2024 | Second cyber sanction: LockBit leader Dmitry Khoroshev | [ASD](https://www.asd.gov.au/news/2024-05-08-australias-second-ever-cyber-sanction-imposed) |
| Sep 2024 | Operation Kraken: takedown of the "Ghost" encrypted organised-crime platform; alleged administrator charged. This is encrypted comms for organised crime, not ransomware | [AFP](https://www.afp.gov.au/news-centre/media-release/afp-operation-kraken-charges-alleged-head-global-organised-crime-app) |
| Oct 2024 | Sanctions on three Evil Corp members. The US charges two alleged Anonymous Sudan operators | [ASD ACTR 2024-25](https://www.cyber.gov.au/publication/annual-cyber-threat-report-2024-2025); [The Register](https://www.theregister.com/2024/10/17/anonymous_sudan_arrests_charges/) |
| Feb 2025 | Zservers sanctioned by Australia, the US and the UK (LockBit hosting) | [TechMonitor](https://www.techmonitor.ai/technology/cybersecurity/us-uk-australia-zservers-sanctions) |
| 30 May 2025 | Mandatory ransomware payment reporting starts (Cyber Security Act 2024 Part 3; 72 hours; turnover over A$3M or a SOCI critical-infrastructure entity) | [Home Affairs factsheet](https://www.homeaffairs.gov.au/cyber-security-subsite/files/factsheet-ransomware-payment-reporting.pdf) |
| 14-17 Jul 2025 | Operation Eastwood (Europol) against NoName057(16) | [Imperva](https://www.imperva.com/blog/operation-eastwood-measuring-the-real-impact-on-noname05716) |
| Jul to Oct 2025 | Qantas obtains a NSW Supreme Court injunction against publication of the stolen data | [The Record](https://therecord.media/qantas-cybercriminals-stolen-data) |
| 20 Nov 2025 | Fifth cyber sanction: Media Land, ML.Cloud, Volosovik and Zatolokin (with the US and UK) | [AFP](https://www.afp.gov.au/news-centre/media-release/afp-supports-government-sanctions-two-dark-web-services-and-their) |
| 1 Jan 2026 | Payment-reporting regime moves to the compliance and enforcement phase. Civil penalty of 60 penalty units (about A$19,800) | [iTnews](https://www.itnews.com.au/news/australias-big-end-of-town-is-paying-ransomware-groups-623791) |
| Mar 2026 | INC Ransom joint advisory (ASD, NCSC NZ, CERT Tonga) | [NCSC NZ](https://www.ncsc.govt.nz/alerts/inc-ransom-affiliate-model-enabling-targeting-of-critical-networks/) |
| 26 Aug 2026 | AFP, FBI and WA Police arrest two alleged TeamPCP members in WA | [BleepingComputer](https://www.bleepingcomputer.com/news/security/australia-arrests-alleged-teampcp-hackers-behind-supply-chain-attacks/amp/) |
| 2026 | Australia leads development of the Counter Ransomware Initiative Global Standards Framework | [Home Affairs](https://www.homeaffairs.gov.au/about-us/our-portfolios/cyber-security/counter-ransomware-initiative) |
| Dec 2026 | Government holds crisis meetings over the multi-company breach wave. The Prime Minister says there is "no indication" of a foreign actor (headline) | [Guardian](https://www.theguardian.com/technology/2026/dec/10/australia-cyber-attack-woolworths-auspost-explained) |

The AFP-led **Joint Policing Cybercrime Coordination Centre (JPC3)** coordinates high-volume cybercrime with industry and international partners. **Operation Aquila** is the joint AFP-ASD standing operation against the highest-harm cybercriminals ([ASD ACTR 2025-26 PDF](https://www.cyber.gov.au/sites/default/files/2026-10/Annual%20Cyber%20Threat%20Report%202025-26.pdf)).

---

## 6. Volume statistics

### 6.1 Leak-site counts

| Year | Australian leak-site victims | Source | Notes |
|---|---|---|---|
| 2020-2022 | 135 attacks (three years combined) | [Academic analysis (Whelan et al.)](https://www.researchgate.net/profile/Chad-Whelan/publication/395266699_Analysing_the_evolution_and_activities_of_ransomware_criminal_groups/links/68eeccabffdca73694b7f3d5/Analysing-the-evolution-and-activities-of-ransomware-criminal-groups.pdf) | Excerpt only; method not reviewed |
| 2024 | 103 | [Breachsense annual report 2025](https://www.breachsense.com/ransomware-reports/annual-report-2025/) | |
| 2025 | 120 (ranked 10th) | Breachsense | |
| 2025 | 140 (1.7%, ranked 10th) | [ransomware.live via Stingrai](https://www.stingrai.io/blog/ransomware-leak-site-statistics-2026) | |
| 2025 (1 Jan to 18 Nov) | 111 | [Brandefense Ransompedia](https://brandefense.io/odin-research/country-reports/australia-2026/) | |
| 2026 (1 Jan to 18 Nov) | 169, from 42 brands | Brandefense | Comparators: NZ 21, Canada 386, UK 377 |
| 2026 (to 9 Dec) | 172 (1.6%, ranked 10th, +22.9%) | ransomware.live via Stingrai | |

Context: global leak-site victims were about 10,561 to 10,977 in 2026, up about 28 to 37% ([Stingrai](https://www.stingrai.io/blog/ransomware-leak-site-statistics-2026)). Australia's share is flat to slightly down. Per capita, one 2026 working paper ranks Australia 22nd of 24 comparator countries for leak-site victims ([SSRN](https://papers.ssrn.com/sol3/Delivery.cfm?abstractid=7482658)).

**Sector distribution, 2026.**
- Brandefense listings: consulting and professional services 24, health 23, construction 12, education 10, retail 10, manufacturing 9, government 6 ([Brandefense](https://brandefense.io/odin-research/country-reports/australia-2026/)).
- RST Cloud, all incident types, September to December 2026 ([RST Cloud](https://www.rstcloud.com/australia-cyber-incidents-september-december-2026/)):

  | Sector | Australia | Worldwide |
  |---|---|---|
  | Retail | 15.2% | 6.8% |
  | Healthcare | 13.6% | 9.5% |
  | Financial services | 10.6% | 8.7% |
  | Schools | 6.1% | 1.0% |
- Ransomware.live sector labels, 2026: professional services 32, retail 27, healthcare 26 ([ransomware.live](https://www.ransomware.live/countrystats/AU)).
- Dragos counted 20 Australian industrial ransomware incidents in Q3 2026, 20 of 23 in the region ([SecurityBrief](https://securitybrief.com.au/story/australia-logs-20-industrial-ransomware-incidents-in-q3)).

**Caveats.**
- Leak-site counts are attacker-controlled claims. Victims who pay quickly are never posted, and some posts are false, recycled or disputed. Brandefense documents several Australian public bodies disputing listings on the record.
- Trackers differ by 15 to 25% for the same year because of different collection, deduplication and country attribution.
- Counts use the victim's head-office country, so foreign breaches that expose Australians are excluded.
- Ransomware.live's "579 total victims for Australia" covers 2023 to 2026 in its current dataset and is not directly comparable with the figures above.

### 6.2 Government incident data

| Financial year | Ransomware incidents responded to by ASD | Notes | Source |
|---|---|---|---|
| FY2023-24 | 121 | Recalled from training data, not re-verified this session | (ACTR 2023-24, not re-verified) |
| FY2024-25 | 138 | 39% of these began with ASD notifying the victim | [ASD](https://www.cyber.gov.au/publication/annual-cyber-threat-report-2024-2025) |
| FY2025-26 | 139 | Extensive incidents rose from 16 to 24 | [ASD PDF](https://www.cyber.gov.au/sites/default/files/2026-10/Annual%20Cyber%20Threat%20Report%202025-26.pdf) |

Other government figures:
- **ReportCyber:** more than 82,000 cybercrime reports in FY2025-26 ([ASD PDF](https://www.cyber.gov.au/sites/default/files/2026-10/Annual%20Cyber%20Threat%20Report%202025-26.pdf)).
- **OAIC:** 1,205 notifiable data breaches in calendar 2025, the highest since 2018 (same source).

### 6.3 Payments

- **Mandatory reporting, first eight months (30 May 2025 to January 2026):** at least 94 payment reports, of which 75 came from businesses and 19 from critical-infrastructure entities. Businesses reported 7 to 13 payments a month. The law protects individual payment amounts from disclosure ([iTnews](https://www.itnews.com.au/news/australias-big-end-of-town-is-paying-ransomware-groups-623791)). No full first-year (to May 2026) official statistic was found.
- **McGrathNicol / YouGov, 2026** (1,000 decision-makers at organisations with 50 or more staff):
  - 78% of breached organisations paid, up from 64% in 2025;
  - 4 in 10 paid within 24 hours;
  - 84% would pay in some circumstances ([Cyber Daily](https://www.cyberdaily.au/security/14433-ransomware-report-78-per-cent-of-australian-victims-pay-up-as-businesses-abandon-negotiations)).
- **Sophos State of Ransomware in Australia 2026** (n=119 victims, January to March 2026, figures in US dollars):
  - 57% paid and got data back (41% in 2025);
  - median demand US$1.34M (US$217k in 2025);
  - median payment US$855k (US$186k in 2025);
  - mean recovery cost US$1.66M ([Sophos PDF](https://assets.sophos.com/X24WTUEQ/at/g5xqcjq59t3xwxw2wrnvfk3/sophos-state-of-ransomware-in-australia-2026.pdf)).
- **Caveat:** the surveys use small, self-selected samples and are vendor-sponsored. They move sharply year to year and conflict with each other. The regulatory count is a floor.
- **ASD self-reported cybercrime cost per business, FY2025-26:** small A$55,400, medium A$141,300 (up 45%), large A$148,100 ([Enact Cyber summary of ACTR 2025-26](https://www.enactcyber.com/blog/asd-annual-cyber-threat-report-2025-26)).

---

## 7. Hacktivists: assessment

**KNOWN.**
- Recorded campaigns against Australia:
  - Anonymous Sudan: 24 claimed DDoS attacks, Mar to Apr 2023 ([CyberCX](https://cybercx.com.au/blog/a-bear-in-wolfs-clothing/)).
  - NoName057(16) against Home Affairs, Oct 2023, tied to Ukraine support.
  - Pro-Russian and pro-Palestinian waves against Australian organisations in 2024 to 2025 ([Cyber Daily](https://cyberdaily.au/security/11467-pro-russian-and-pro-palestinian-hacktivists-responsible-for-a-wave-of-cyber-attacks-against-australian-orgs); [Radware alert, Nov 2024](https://www.radware.com/getattachment/af09f5a0-98f2-4cd9-9fe1-84658eb81bcd/Threat-Alert-Hacktivists-targeting-Australia-Nov-2024.pdf.aspx)).
  - Iran-conflict-linked DoS in March 2026.
  - A 313 Team claim in April 2026.
- ASD recorded fewer DoS incidents in FY2025-26, because there was no coordinated campaign, but more severe ones.
- ASD assesses ([ASD PDF](https://www.cyber.gov.au/sites/default/files/2026-10/Annual%20Cyber%20Threat%20Report%202025-26.pdf)) that hacktivists:
  - are "increasingly willing to engage in disruption activities that pose a threat to Australia";
  - will benefit from AI;
  - can affect Australia through its supply chains. ASD's example is the March 2026 Iranian claim against Stryker, a US medical supplier to Australia.
- Pro-Russia groups have reached OT through exposed VNC, causing physical damage in some cases abroad.

**INFERRED.**
- Hacktivist DDoS capability is commodified and reactive to events. Plausible near-term triggers include Australian Ukraine aid, Middle East positions, AUKUS and regional elections.
- The NAB DDoS of 9 December 2026 is unattributed. It should not be assumed to be hacktivist until claimed or attributed.
- Claims of OT access, such as the February 2026 wastewater claim, are often exaggerated but should trigger checks for exposed HMI and VNC.
- No India/Pakistan-event campaign specifically targeting Australia was found in this session.

---

## 8. Youth and insider cybercrime

- **KNOWN:** Researchers counted at least 295 arrests linked to "The Com" network in 33 countries, including Australia, where matters are before the courts ([Guardian, Jul 2026](https://www.theguardian.com/technology/ng-interactive/2026/jul/21/764-network-gamification-of-harm-the-com-cybercrime-ntwnfb)). Scattered Spider and ShinyHunters, which drove the Qantas breach, are part of this youth-dominated English-speaking ecosystem ([Fortune](https://fortune.com/2026/01/01/feds-hunt-teenagers-hacking-crypto-gaming/)).
- **KNOWN:** Two West Australian men aged 21 and 23 were arrested in August 2026 over the TeamPCP supply-chain credential-theft campaign ([BleepingComputer](https://www.bleepingcomputer.com/news/security/australia-arrests-alleged-teampcp-hackers-behind-supply-chain-attacks/amp/)).
- **KNOWN:** ReportCyber reports from victims aged 17 and under rose 15% in FY2025-26 ([ASD PDF](https://www.cyber.gov.au/sites/default/files/2026-10/Annual%20Cyber%20Threat%20Report%202025-26.pdf)).
- **KNOWN (insider):** In April 2026 a person was charged over the alleged removal of more than 5,600 state Treasury documents ([Brandefense](https://brandefense.io/odin-research/country-reports/australia-2026/), citing iTnews).
- **Gap:** No 2025-2026 AFP media release specifically warning about The Com or youth recruitment into ransomware was located.

---

## 9. Could not verify (this session)

1. **Earlier ASD co-signed advisories.** The exact URLs and dates of the ASD co-signed #StopRansomware advisories for LockBit (2023), ALPHV/BlackCat (2023), Akira (2024; update Nov 2025), Medusa (Mar 2025) and Ghost/Cring (Feb 2025) were not re-fetched. Treat their listing as background knowledge.
2. **ALPHV.** The FBI disruption (Dec 2023) and the exit scam (Mar 2024) were not re-verified.
3. **Medibank and REvil.** The October to November 2022 AFP public statement attributing Medibank to Russia-based actors (loosely REvil-linked) was not re-fetched. The government-level link is the January 2024 Ermakov sanction.
4. **Scattered Spider and The Com arrests.** US and UK arrests in 2024 to 2025 were not re-verified. No Australian arrest tied to the Qantas breach was found.
5. **Payment-reporting first year.** No full first-year statistic for the regime (to 30 May 2026) and no Home Affairs annual report on it was found. Figures stop at January 2026 (iTnews).
6. **Unverified figures and attributions.**
   - The FY2023-24 ASD ransomware incident count (121) is from training knowledge.
   - The "almost 100 big-four bank staff logins" figure is from a headline only.
   - Who is behind the Woolworths (KrimCo claim unconfirmed), Australia Post, Coles, Bunnings and NAB incidents of December 2026 is unknown.
7. **Leak-site counts for 2022 and 2023.** No reliable Australian leak-site counts for these years were retrieved. Ransomware.live year pages render client-side and could not be read.
8. **Other named groups.** RansomHub, Sarcoma, Lynx and DragonForce were not individually verified against named Australian victims in this session. RansomHub went silent in April 2026 per Stingrai.
9. **India/Pakistan-event hacktivism.** No specific campaign against Australia was found.
10. **2027 Dataleaks and Silent Ransom Group.** The link rests on one forensic firm's comments to the ABC and on DomainTools infrastructure overlap. It is not confirmed by government.
11. **Late-session searches.** Firecrawl search credits ran out late in the session. Some later checks used an alternative search tool, with lighter verification.
