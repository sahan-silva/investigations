# Cyber attacks on Australia: threat assessment (December 2026)

A defensive, open-source assessment of cyber attacks affecting Australia from 2022 to 10 December 2026: who is behind them, how stolen data is misused, ten scenarios for the year ahead, and actions for authorities and defenders.

## Bottom line
- Most incidents are criminal and most are never publicly attributed: 26 of 54 catalogued incidents have no named actor, and 8 rest on government attribution or charges.
- The highest-consequence threat is quiet state access to critical infrastructure. ASIO disclosed one such compromise in June 2026 without naming the state.
- The same basic weaknesses recur: missing multi-factor authentication, exposed services, over-retained data, outsourced contact centres, and logins that can export everything.
- Proven harm from stolen data is concentrated in scams, account takeover and tax fraud. No national measure links breaches to later losses.
- AI moved from research into real attacks during 2025 and 2026.
- AI can favour defenders if Australia gets fast at fixing, not just finding. The report sets out eight moves, a scorecard and what AI will not fix (added 10 December 2026).
- The December 2026 wave is unattributed. Leading explanation: several unrelated criminal actors (about 50%, low confidence).

## Layout
- `report/cyber-australia-report.html`: the visual report (self-contained HTML)
- `research/01` to `07`: cited research notes, one per stream, each ending with a "could not verify" list. `08` is the defensive AI strategy follow-up
- `data/`: datasets behind every chart and table. `scenarios.json` and `actor_sector_matrix.json` are analyst assessments, not measurements. In `defensive_ai.json` the evidence rows are sourced and the moves and targets are assessment
- `code/exposure_model.py`: breach-overlap model. `code/build_report.py`: rebuilds the report from `data/`

Rebuild: `python3 code/exposure_model.py && python3 code/build_report.py`

## Caveats
- Public sources only. No exploitation detail is included.
- A search tool's daily allowance ran out partway through the research, so some late-2026 items rest on fewer sources than planned.
- December 2026 figures are days old and still moving. Eight minor 2026 incidents rest on secondary sources only.
- Likelihoods and probabilities are judgements. See "Limits, assumptions and what to verify" in the report.
