"""Exposure overlap model: how many large breaches does a typical Australian adult sit in?

ASSESSMENT, not measurement. Treats each large breach as an independent draw with
probability (people affected x discount) / adult population, then computes the exact
Poisson-binomial distribution. Independence is wrong in detail (customers of one
national brand are more likely to be customers of another), so the share exposed at
least once is probably a little lower, and the share exposed many times a little
higher, than shown. Run: python3 code/exposure_model.py
"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "data")
ADULTS = 21_300_000  # assumption: about 21.3m residents aged 18+ in 2026 (ABS population about 27.9m)
# People-affected figures from data/incidents.json. Latitude uses the 7.9m licence-number figure,
# not the 14m records figure (which includes New Zealand and duplicates).
BREACHES = [("Optus 2022", 9_500_000), ("Medibank 2022", 9_700_000), ("Latitude 2023", 7_900_000),
            ("MediSecure 2024", 12_900_000), ("Qantas 2025", 5_700_000), ("Woolworths 2026", 14_000_000),
            ("Australia Post 2026", 5_000_000), ("MyDeal 2022", 2_200_000), ("Quest 2026", 1_900_000)]
CASES = [("Face value", 1.0), ("30% discount for duplicates, closed accounts, non-residents", 0.7), ("50% discount", 0.5)]

def dist(ps):
    d = [1.0]
    for p in ps:
        n = [0.0] * (len(d) + 1)
        for k, v in enumerate(d):
            n[k] += v * (1 - p); n[k + 1] += v * p
        d = n
    return d

out = {"adults": ADULTS, "breaches": [{"name": n, "people": p} for n, p in BREACHES], "cases": []}
for name, disc in CASES:
    ps = [min(0.95, p * disc / ADULTS) for _, p in BREACHES]
    d = dist(ps)
    out["cases"].append({"case": name, "discount": disc, "mean_breaches": round(sum(ps), 2),
                         "p_at_least_1": round(1 - d[0], 3), "p_at_least_2": round(1 - d[0] - d[1], 3),
                         "p_at_least_3": round(1 - sum(d[:3]), 3), "p_at_least_4": round(1 - sum(d[:4]), 3)})
json.dump(out, open(os.path.join(DATA, "exposure_model.json"), "w"), indent=1)
for c in out["cases"]:
    print(c)
