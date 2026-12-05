# MH370 Inmarsat SATCOM dataset (BTO / BFO / ephemeris)

Compiled 2026-12-05. These are research inputs for recomputing the BTO arcs and BFO residuals.

## Files
- `satcom.json`:
  - `constants`: calibration values (BTO bias, offsets, sigmas, BFO bias, frequencies, satellite, Perth GES, KLIA, df_sat+df_AFC table, last radar, fuel).
  - `key_measurements`: 19 curated rows for arcs 1 to 7, the C-channel calls and the takeoff/climb/cruise points, with usability flags per source.
  - `log_records`: 181 rows from the GES log, 16:00:13 to 00:19:38. They cover every R-channel RX message (with BTO and BFO), every C-channel RX message (BFO only) and the key P-channel TX events (log-on confirms/acks, and the hourly Log-on Interrogations including the unanswered 01:15:56).
- `ephemeris.json`: Inmarsat-3F1 ECEF position and velocity. The published rows are verbatim from the source. The DERIVED rows are interpolated at the measurement times.

## Sources (primary first)
1. Inmarsat signalling-unit log, released by Malaysia DCA on 27 May 2014 ("MH370 Data Communication Logs", 47 pp). Copy used: i2.cdn.turner.com/cnn/2014/images/05/27/flight.370.data.logs.pdf. The ms timestamps, raw BTO and BFO come from here. The extraction is complete: the C-channel counts (51 values at 18:39, 29 at 23:14) match Inmarsat's stated counts exactly.
2. ATSB AE-2014-054, "MH370 - Definition of Underwater Search Areas" (26 Jun 2014, revised 18 Aug 2014). The current ATSB-hosted copy is media/5668327/ae2014054_mh370__search_areas_30jul2015.pdf. From Appendix G: Table 1 (BTO calibration geometry), Table 2 (the 17 KLIA BTOs giving the mean bias of -495,679 us), Table 3 (satellite ECEF position and velocity), Table 4 (df_sat+df_AFC) and Tables 5/6 (BFO worked examples, bias 152.5 Hz). The body adds the 4,600 us log-on correction and Analysis A's error model (BTO sigma 26 us; BFO bias uniform over 147-152 Hz, sigma 5 Hz).
3. Ashton, Bruce, Colledge & Dickinson (Inmarsat), "The Search for MH370", J. Navigation 68(1) 2015, doi:10.1017/S037346331400068X. Table 1 is the raw key messages, Tables 2-3 the calibration, Table 4 the ephemeris (identical to ATSB Table 3), Table 5 the BFO bias of 150 Hz, Table 6 the corrected BTOs (12520 and 18400), Table 9 the per-term BFO breakdown, and Fig 8 the sub-satellite points.
4. ATSB, "MH370 - Definition of Underwater Search Areas" (3 Dec 2015). Appendix A has the Inmarsat key-data table and the N*7820 us anomaly. Pages 8-17 cover the end-of-flight sequence (flame-outs, APU, SDU timing) and the Boeing range/performance assumptions.
5. Davey, Gordon, Holland, Rutten & Williams (DSTG), *Bayesian Methods in the Search for MH370*, Springer 2016 (open access), plus the ATSB-hosted pre-publication draft of 3 Dec 2015.
   - Ch.5 gives T_nom = 499,962 us and T_channel(R1200) = -4,283 us, the sigmas (29 / 62 / 43 us), the BFO model with the AES compensation details, the BFO noise (7 Hz) and the bias prior (tarmac value 150 Hz, sd 25 Hz).
   - Table 10.1 lists the measurements used.
   - Ch.4 covers the radar prior from 18:01:49; the 18:22:12 radar point was not used.
6. Malaysia Safety Investigation Report MH370/01/2018 (s1.1.3) and Factual Information (Mar 2015). These give the last radar contact (18:22:12, "10 nm after waypoint MEKAR") and the fuel figures (49,100 kg at departure; 43,800 kg at the 17:06:43 ACARS report). The fuel figures were confirmed only through search excerpts of the SIR/FI, not a full-text read.
7. Secondary sources, used only for the context flagged below: Iannello (mh370.radiantphysics.com) and mh370wiki.net.

## Derived (not published) values, flagged in the files
- `bto_corrected_us` for the anomalous R1200 acks: 18:25:34 = 51700 - 5x7820 = 12600 and 00:19:37 = 49660 - 4x7820 = 18380. These apply the DSTG/ATSB N*7820 rule; neither source prints the corrected number.
- `derived_sat_aircraft_range_km` = c(BTO_corr + 495679 us)/2 - |sat - Perth|.
  - The satellite position comes from cubic Hermite interpolation of ATSB Table 3 (positions plus velocities). Before 16:30 it is linearly interpolated from calibration Table 1.
  - Sanity check: the KLIA ground BTO 14820 gives 37,299.0 km against the true 37,296.0 km. That +3 km is the same as ATSB's -6.3 km round-trip error.
  - The derived elevations (56.0 deg at 19:41, 39.8 deg at 00:11) agree with Inmarsat's initial-analysis contours (55 deg, 40 deg).
- Arc central angle and elevation assume a spherical Earth at 10.668 km (FL350), so they are approximate. For real arcs, intersect the range sphere with a WGS-84 ellipsoid at your chosen altitude.
- Perth lat/lon (-31.8042, 115.8873) was converted from the published ECEF via WGS-84. The ECEF is given only to 0.1 km, so altitude is undetermined to about 100 m.
- Inclination of about 1.64 deg is computed as asin(z_max / r).
- The last-radar lat/lon (about 6.57N 96.35E) is computed from "10 NM past MEKAR (6.5N, 96.5E) on ~296T". No official lat/lon exists, and the earlier guess of 6.97N 97.7E is not supported.

## Arc ranges (derived, from corrected BTO)
| Arc | UTC (log) | BTO raw | BTO corr | BFO | range sat-AC (km) | approx elev (deg) |
|---|---|---|---|---|---|---|
| 1 | 18:25:27.421 | 17120 | 12520 | 142 | 36905.4 | 53.2 |
| (1) | 18:28:05.904 / 14.904 | 12500 / 12480 | same | 144 / 143 | 36901.9 / 36898.9 | 53.2 / 53.3 |
| 2 | 19:41:02.906 | 11500 | 11500 | 111 | 36745.6 | 56.0 |
| 3 | 20:41:04.904 | 11740 | 11740 | 141 | 36786.0 | 55.3 |
| 4 | 21:41:26.905 | 12780 | 12780 | 168 | 36954.7 | 52.3 |
| 5 | 22:41:21.906 | 14540 | 14540 | 204 | 37238.6 | 47.7 |
| 6 | 00:10:59.928 | 18040 | 18040 | 252 | 37803.7 | 39.8 |
| 7 | 00:19:29.416 | 23000 | 18400 | 182 | 37862.0 | 39.0 |
| 7' | 00:19:37.443 | 49660 | 18380 (derived) | -2 | 37859.0 | 39.1 |

ATSB does not publish arc radii in km in any report consulted. It states a +/-10 km arc tolerance (2014), later a 5 NM tolerance at the 7th arc, and rings computed at 10,000 m altitude.

## Discrepancies and caveats
1. **Timestamps.** ATSB/Inmarsat tables round up (19:41:03, 20:41:05, 21:41:27, 22:41:22, 00:11:00). DSTG Table 10.1 truncates (19:41:02, 00:10:59, etc.). The log gives the ms times used here. The GES Log-on Interrogations themselves went out at 19:41:00.910, 20:41:02.907, 21:41:24.907, 22:41:19.907 and 00:10:58.000. DSTG Ch.2 quotes those LOI times as the "handshake" times.
2. **BFO bias.** It is 150 Hz in Inmarsat/Ashton Table 5 and is the DSTG tarmac mean. The ATSB Aug-2014 revised Tables 5/6 use 152.5 Hz, and ATSB Analysis A used uniform 147-152. DSTG treats the bias as unknown with sd 25 Hz.
3. **BTO bias sign convention.** DSTG prints BTO = T - T_nom + T_channel with T_channel = -4283. Numerically, ATSB's -495,679 = -(499,962 - 4,283), so the DSTG channel term must effectively be +4283 under ATSB's convention. Use the ATSB form: R = c(BTO - bias)/2 - R_GES.
4. **18:25-18:28 BFOs** (142, 273, 176/175/172, 144/143).
   - Inmarsat used 142 and discounted 18:25:34-18:28:15.
   - DSTG rejects the 18:25 BFOs but uses the 18:28:05 and 18:28:14 BTO and BFO.
   - Holland (arXiv 1702.02432) attributes the 273 Hz peak to the SDU oscillator warm-up.
5. **00:19 BFOs** (182, -2) are not steady-state. Using them to infer descent rate is an interpretation, not a calibrated measurement.
6. **df_sat+df_AFC** exists only at the 11 tabulated times (ATSB Table 4). Inmarsat's satellite and EAFC algorithm is proprietary. Interpolate with care, especially around the 19:19-20:26 eclipse.
7. **C-channel BFO values** are averages: 88 Hz at 18:39 (mean 87.8 of 51 values) and 217 Hz at 23:14 (mean 217.3 of 29). The ATSB (2015) flight test found that C-channel bias equals R-channel bias.
8. **Log quirks.** A few early rows in the released log carry a P10500 channel name with an "R-Channel RX" type (16:07:18.405, 16:28:13.905) or a "P-Channel RX" type (16:06:50.905). They are kept as published.
9. **Ephemeris.** Only Table 3 (11 epochs, 5-dp velocities) is published; no TLE or orbit file was released. The interpolated rows are derived.
10. **Fuel and performance.**
    - The 49,100 kg and 43,800 kg figures come from Malaysian reports, via search excerpts.
    - The Boeing assumptions are summarised from ATSB Dec 2015 (no Boeing fuel-flow tables are public).
    - The Trent 892 engine type comes from secondary sources.
    - The 1.5% PDA/fuel factor comes from secondary sources (the leaked OFP via independent researchers) and is not primary-verified.
11. ATSB's original 2014 media URLs (and the Oct 2014 "Flight Path Analysis Update" PDF) are 404 at the old paths. The Oct 2014 update content was not read directly.
