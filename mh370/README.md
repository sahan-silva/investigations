# MH370 investigation

An evidence-based look at what happened to Malaysia Airlines flight MH370 (8 March 2014). It scores every credible scenario against the public data, refits the Inmarsat satellite data from scratch, and lists the gaps, missed leads and where to search next.

Written 5 December 2026. The search is still running. Ocean Infinity's phase 3 was due to resume on 6 Dec 2026, but Malaysia had not confirmed the date publicly at the time of writing.

## Bottom line

| Question | Answer | Confidence (judgement) |
|---|---|---|
| Most likely scenario | A deliberate diversion by someone at the controls, almost certainly from the cockpit. The aircraft then flew south until its fuel ran out. | ~70% |
| Any deliberate human act (crew or hijacker) | Yes | ~80% |
| Most likely area, from the satellite data alone | Within ~25 NM of the 7th arc at 32.4–37.3°S. Best estimate 34.7°S, 93.2°E. Mostly already searched. | ~55% |
| Where to look now | Same latitudes but beyond the searched strips (piloted glide); gaps in earlier sonar; the thinly covered 28–33°S stretch | ~75% of remaining chance |

The percentages are the author's judgement after weighing the evidence. Only the endpoint band comes from a model. The official investigations (ATSB 2017, Malaysia 2018) list the cause as undetermined.

### Scenario scores

| Scenario | Probability |
|---|---|
| Deliberate crew diversion, unpiloted end (fuel exhaustion, spiral dive) | 42% |
| Deliberate crew diversion, piloted to the end | 28% |
| Third-party hijack | 10% |
| Fire or depressurisation, then a "ghost flight" | 8% |
| Electrical or mechanical failure | 5% |
| Unknown combination | 5% |
| Northern route with faked satellite data | 1% |
| Shootdown, Diego Garcia, remote takeover, landing elsewhere | <1% |

Accident scenarios fail mainly on the **second** turn: after an hour of navigating past Penang, the aircraft turned south between 18:28 and 18:40 UTC and then flew steadily for about six hours. Diego Garcia and the Maldives sit about 2,000 km off the 7th-arc range. The northern branch of the arc (Kazakhstan) is excluded by the Doppler (BFO) data and by the Indian Ocean debris.

## Repository layout

| Path | Contents |
|---|---|
| `report/MH370-report.html` | The full report: map, scenario table, calculations, gaps, recommendations, verification list, sources. Open it in a browser. |
| `code/model.py` | Satellite geometry: BTO → range, BFO model (uplink and downlink Doppler, terminal compensation, published δf_sat + δf_AFC) |
| `code/fit.py` | Fits straight autopilot tracks (great-circle and constant-track) to the BTO and BFO data. Also sweeps ground speed. |
| `code/posterior.py` | Weights fits over speed, path type and BFO bias (150 / 152.5 Hz) to give an endpoint distribution |
| `code/mapgen.py` | Draws the SVG map (arcs, fitted track, search swaths) |
| `data/satcom.json` | Inmarsat log (181 records), calibration constants, curated key measurements, with sources |
| `data/ephemeris.json` | Inmarsat-3 F1 position and velocity (ATSB Table 3) plus interpolated rows |
| `data/README.md` | Data sources and discrepancies |
| `research/01–04` | Working notes with tagged citations: official record; search status to Dec 2026; debris, drift and hydroacoustics; satellite analyses, WSPR and fringe theories |

## Reproduce

```bash
pip install numpy scipy
cd code
python3 fit.py         # best fits + speed sweep
python3 posterior.py   # endpoint distribution (takes a few minutes)
python3 mapgen.py      # writes map.svg
```

### Model checks (against data not used in the fit)
- 17:07 (known position): predicted BFO 130 Hz, observed 132 Hz
- On the ground at KLIA: predicted 88 Hz, observed ~88 Hz
- 18:40 call: 88 Hz requires a heading of about 180–200°, so the turn south came before 18:40
- 23:14 call: predicted 220 Hz on the best-fit track, observed 217 Hz
- End of flight: implied descent of ~4,300 ft/min at 00:19:29 and ~14,700 ft/min at 00:19:37

### Key assumptions
1. No pilot input after ~19:41, with constant speed and a straight track. If this is wrong, the endpoint can move hundreds of km.
2. No wind modelling. Speeds are ground speeds.
3. Constant FL350, and the BFO bias is stable. Switching from 150 to 152.5 Hz moves the endpoint about 2° north.
4. The ATSB ephemeris and Inmarsat compensation model are correct. Inmarsat's exact algorithm is proprietary.
5. The 18:22–19:41 leg is unconstrained.

## Gaps and missed leads
- The 18:22–19:41 leg is unexplained. Raw Malaysian and Indonesian radar data has never been released.
- No one knows why the satellite terminal was repowered at 18:25.
- The search width assumed an unpiloted end. A piloted glide could reach 100+ NM from the arc.
- The large flaperon barnacles held by the French judiciary have never been isotope-tested.
- About 240,000 km² of sonar data has not been re-reviewed with modern automated detection.
- No hydrophone calibration has been done along the arc (Kadri 2024).
- The police report, the FBI simulator analysis and the French flaperon examination are unpublished.
- There has been no official probability update since 2017.

## Verify before trusting
- The 6 Dec 2026 restart. Families were told, but Malaysia's Transport Ministry and Ocean Infinity had not confirmed it as of 5 Dec.
- Quotes from the 2018 Malaysian report. They come from secondary sources and should be checked against the PDF.
- The simulator data and the first officer's phone near Penang rest on leaked police files and press reports.
- Search coverage maps for 2025–26 are unpublished.
- The University of Liverpool WSPR validation study had published no result as of May 2026.

## Main sources
- ATSB, *The Operational Search for MH370* (3 Oct 2017); *First Principles Review* (2016); *Definition of Underwater Search Areas* (2014–15)
- Davey et al., *Bayesian Methods in the Search for MH370* (DSTG, Springer 2016)
- Ashton et al., *Journal of Navigation* 68 (2015), doi:10.1017/S037346331400068X
- Holland, arXiv:1702.02432 / IEEE AESM (2018)
- Malaysian ICAO Annex 13 Safety Investigation Report (30 Jul 2018)
- Inmarsat SATCOM log released by Malaysia DCA (27 May 2014)
- CSIRO drift reports I–IV (Griffin et al. 2016–17); GEOMAR (2016, 2019); Nesterov, *Ocean Science* (2018); Miron et al., arXiv:1903.06165
- Al-Qattan, Herbert et al., *AGU Advances* (2023), doi:10.1029/2023AV000915
- Kadri, *Scientific Reports* 14 (2024), doi:10.1038/s41598-024-60529-1
- AP/PBS (8 Mar 2026), Ocean Infinity (8 Mar 2026), Malay Mail (29 Jun 2026), Bernama and FMT (5 Dec 2026)

The `research/` notes have full citations and URLs.
