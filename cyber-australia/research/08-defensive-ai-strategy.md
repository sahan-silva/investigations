# 08 Defensive AI strategy: how Australia can lead with AI on the defender's side

Written 10 December 2026 as a follow-up to the main assessment. Unlike notes 01 to 07, this was written by the orchestrator directly from primary sources, without a separate research stream. Evidence is tagged [K] known from a cited source, [I] inferred, [G] judgement or guess.

## Core argument

- [K] AI now finds software flaws at scale. Published flaw records in 2026 ran at 2.3 times the 2025 level. (arXiv 2611.26601)
- [K] Fixing has not sped up. Median time to fix a coordinated disclosure was 96 to 119 days, as in every year since 2016. Bulk AI reports to outside maintainers were fixed 5 to 26% of the time, curated ones 58 to 94%. (arXiv 2611.26601)
- [K] Open-weight models reach closed-model scores about 8 months later. (arXiv 2611.26601)
- [K] ASD says "simply identifying vulnerabilities does not, on its own, strengthen security", that fundamentals come first, and that autonomous actions should be "narrowly scoped, preapproved and reversible". (ASD, Opportunities for AI in cyber defence, September 2026)
- [I] So the scarce resource is absorbing fixes, not finding flaws. A country leads by fixing fastest, getting defenders early access to the strongest models, and proving results on its own data.
- [G] Australia is well placed to be the fastest adopter because it has one national cyber agency, one sharing platform and an open strategy cycle (Horizon 2, 2026 to 2028).

## Evidence

| Area | Finding | Tag | Source |
|---|---|---|---|
| Flaw finding at scale | Anthropic's restricted program grew from about 50 to about 200 organisations in more than 15 countries on 2 June 2026; partners found more than 10,000 high or critical flaws. Australia is not named. | K, vendor self-report | https://www.anthropic.com/research/expanding-project-glasswing |
| Flaw finding at scale | Microsoft's multi-model agent system scored 88.45% on a 1,507-task benchmark and found 16 Windows flaws fixed in the May 2026 monthly update. | K, vendor self-report | https://www.microsoft.com/en-us/security/blog/2026/05/12/defense-at-ai-speed-microsofts-new-multi-model-agentic-security-system-tops-leading-industry-benchmark/ |
| Trusted access | OpenAI announced a security research agent and plans for a tiered trusted access program for defenders on 10 December 2025. | K, vendor statement | OpenAI, "Strengthening cyber resilience", 10 Dec 2025 |
| Alert triage | Five common agent designs missed at least 40.4% of attack alerts; an investigator, challenger and judge design missed 3.1% with 18.4% sent to humans (F1 0.958). A 9-billion-parameter open-weight model reached F1 0.952. | K, preprint, one dataset family | https://www.alphaxiv.org/abs/2610.10608 |
| Agents can be tricked | Planted instructions in evidence cut triage success to 44 to 73%; task-matched protection restored 87 to 95%. | K, preprint | https://www.alphaxiv.org/abs/2611.02605 |
| Attack and defence together | 466 games, 12 agents: attack and defence skill correlated at r = 0.85. Leaders kept their service safe in 81 to 83% of rounds against 43 to 61%. Patching after a breach held the next round 60% against 9%. Partial patches left a second route in 21% of games. | K, preprint, game setting | https://www.alphaxiv.org/abs/2610.19005 |
| Deception | Stateful decoys cut defender cost per session about 63%. Cost to the attacker is not measured. | K, preprint | https://www.alphaxiv.org/abs/2611.34770 |
| Phishing detection | Models primed for suspicion detected 97% of phishing emails. | K, lab study | https://www.alphaxiv.org/abs/2412.00586 |
| Australian guidance | ASD guides on AI in cyber defence (May 2026, updated September, co-sealed by Canada, New Zealand, UK) and on careful adoption of agentic AI (24 July 2026). | K | https://www.cyber.gov.au/about-us/view-all-content/news/careful-adoption-of-agentic-ai-in-cyber-defence |
| Strategy hooks | Horizon 2 launched 11 June 2026 with A$89.3m in 2026-27: telco upstream blocking, review of law on defensive measures, crisis arrangements for AI incidents. ASD's sharing platform has sent about 3 million indicators to about 450 partners. No action funds defensive AI by name. | K | https://www.homeaffairs.gov.au/about-us/our-portfolios/cyber-security/strategy/horizon-2 |

## The eight moves (all [G], proposals not programs)

See `data/defensive_ai.json` for the full text, owners, timing and the mapping to scenarios S1 to S10 and to the root causes in note 07.

1. National patch-speed program, with published time-to-patch.
2. Defender-first access to the strongest models for ASD, the AI Safety Institute and critical infrastructure operators.
3. Authorised AI agents continuously testing government internet-facing services.
4. A shared on-shore AI triage service for organisations with no security team.
5. A scam shield at telcos, platforms and banks, with breach notices linked to fraud data.
6. Machine-speed sharing and blocking, and 72-hour reporting of AI incidents.
7. Decoys and tripwires in critical infrastructure.
8. A national proving ground that tests defensive AI on Australian data before government buys.

## What AI does not fix

Multi-factor sign-in, deleting unneeded data, a login on every public service, export limits per account, and caller verification before help-desk resets. These opened most breaches in the catalogue and need decisions, not models.

## Key assumptions

- Model developers will admit Australian agencies and operators to restricted programs.
- The frontier to open-weight gap stays at months.
- Vendor and research results carry over to Australian networks.
- Agencies can absorb a higher volume of fixes when AI does the testing.

## Could not verify

- Whether any Australian organisation is already in a restricted defensive AI program. Absence from public lists is not proof.
- Vendor figures (10,000 flaws, 88.45%) against independent evaluation.
- The arXiv preprints are not yet peer reviewed, and several are weeks old.
- ASD sharing-platform partner count (about 450 in one source, more than 550 in another).
- Scorecard "now" values for patch time and AI triage are unpublished, so the baselines are unknown, and every 2028 target is a judgement.
