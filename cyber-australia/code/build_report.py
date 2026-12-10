"""Build report/cyber-australia-report.html from the JSON files in data/.

Run: python3 code/exposure_model.py && python3 code/build_report.py
Every chart is drawn from the data files, so a corrected number in data/ flows into the report.
"""
import json, os, re, html, math, collections

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
D = lambda n: json.load(open(os.path.join(ROOT, "data", n + ".json")))
E = html.escape
REPO = "https://github.com/sahan-silva/investigations/blob/main/cyber-australia/"

inc, stats, attrs, sanc = D("incidents"), D("statistics"), D("state_attributions"), D("sanctions")
crim, misuse, ai, pol, roots = D("criminal_actors"), D("misuse_pathways"), D("ai_trends"), D("policy_timeline"), D("root_causes")
scen, matrix, expo, rvol = D("scenarios"), D("actor_sector_matrix"), D("exposure_model"), D("ransomware_volume")

# ---------- helpers ----------
def fmt(n):
    if n is None: return "not published"
    if n >= 1e9: return f"{n/1e9:.2f}b"
    if n >= 1e6: return f"{n/1e6:.1f}m".replace(".0m", "m")
    if n >= 1e4: return f"{n/1e3:.0f}k"
    return f"{n:,.0f}"

def link(url, text="source"):
    return f'<a href="{E(url)}">{E(text)}</a>' if url and url.startswith("http") else ""

def table(head, rows, cls=""):
    h = "".join(f"<th>{E(c)}</th>" for c in head)
    b = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'<div class="scroll"><table class="{cls}"><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div>'

def details(summary, inner):
    return f"<details><summary>{E(summary)}</summary>{inner}</details>"

def figure(title, svg, note, data_table=""):
    return (f'<figure><figcaption>{E(title)}</figcaption><div class="scroll">{svg}</div>'
            f'<p class="note">{note}</p>{details("Show the numbers", data_table) if data_table else ""}</figure>')

def nice_max(v):
    e = 10 ** math.floor(math.log10(v)); m = v / e
    for s in (1, 1.5, 2, 2.5, 3, 4, 5, 6, 8, 10):
        if m <= s: return s * e
    return 10 * e

def bars(labels, series, names, yfmt=fmt, w=720, h=300, tips=None):
    """Vertical bars; series is a list of value lists, stacked in order."""
    L, R, T, B = 54, 12, 14, 44
    n = len(labels); tot = [sum((s[i] or 0) for s in series) for i in range(n)]
    top = nice_max(max(tot)); pw, ph = w - L - R, h - T - B; bw = min(46, pw / n * 0.62)
    o = [f'<svg viewBox="0 0 {w} {h}" role="img" style="min-width:520px">']
    for g in range(5):
        y = T + ph - ph * g / 4
        o.append(f'<line class="grid" x1="{L}" x2="{w-R}" y1="{y:.1f}" y2="{y:.1f}"/><text class="ax" x="{L-8}" y="{y+4:.1f}" text-anchor="end">{yfmt(top*g/4)}</text>')
    for i, lab in enumerate(labels):
        cx = L + pw * (i + .5) / n; y0 = T + ph
        for si, s in enumerate(series):
            v = s[i] or 0
            if not v: continue
            bh = ph * v / top
            tip = (tips[i] if tips else f"{lab}: {yfmt(v)}" + (f" ({names[si]})" if len(series) > 1 else ""))
            o.append(f'<rect class="s{si+1}" x="{cx-bw/2:.1f}" y="{y0-bh+ (1 if si else 0):.1f}" width="{bw:.1f}" height="{max(bh-(1 if si else 0),1):.1f}" rx="3" data-tip="{E(tip)}"/>')
            y0 -= bh
        if tot[i]:
            o.append(f'<text class="val" x="{cx:.1f}" y="{y0-5:.1f}" text-anchor="middle">{yfmt(tot[i])}</text>')
        parts = lab.split("|")
        for pi, p in enumerate(parts):
            o.append(f'<text class="ax" x="{cx:.1f}" y="{T+ph+16+pi*13}" text-anchor="middle">{E(p)}</text>')
    o.append("</svg>")
    leg = ""
    if len(series) > 1:
        leg = '<div class="legend">' + "".join(f'<span><i class="sw s{i+1}"></i>{E(nm)}</span>' for i, nm in enumerate(names)) + "</div>"
    return leg + "".join(o)

def lines(labels, series, names, yfmt=fmt, w=720, h=300):
    L, R, T, B = 54, 130, 14, 34
    top = nice_max(max(v for s in series for v in s if v)); pw, ph = w - L - R, h - T - B; n = len(labels)
    X = lambda i: L + pw * i / (n - 1); Y = lambda v: T + ph - ph * v / top
    o = [f'<svg viewBox="0 0 {w} {h}" role="img" style="min-width:520px">']
    for g in range(5):
        y = T + ph - ph * g / 4
        o.append(f'<line class="grid" x1="{L}" x2="{w-R}" y1="{y:.1f}" y2="{y:.1f}"/><text class="ax" x="{L-8}" y="{y+4:.1f}" text-anchor="end">{yfmt(top*g/4)}</text>')
    for i, lab in enumerate(labels):
        o.append(f'<text class="ax" x="{X(i):.1f}" y="{h-12}" text-anchor="middle">{E(lab)}</text>')
    ends = []
    for si, s in enumerate(series):
        pts = [(X(i), Y(v)) for i, v in enumerate(s) if v]
        o.append(f'<polyline class="ln l{si+1}" points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}"/>')
        for i, v in enumerate(s):
            if v: o.append(f'<circle class="s{si+1} ring" cx="{X(i):.1f}" cy="{Y(v):.1f}" r="4.5" data-tip="{E(names[si])}, {E(labels[i])}: A${v:,.0f}"/>')
        ends.append([pts[-1][1], si, s[-1]])
    ends.sort()
    for k in range(1, len(ends)):
        if ends[k][0] - ends[k-1][0] < 15: ends[k][0] = ends[k-1][0] + 15
    for y, si, v in ends:
        o.append(f'<text class="val" x="{w-R+10}" y="{y+4:.1f}">{E(names[si])} {yfmt(v)}</text>')
    o.append("</svg>")
    leg = '<div class="legend">' + "".join(f'<span><i class="sw s{i+1}"></i>{E(nm)}</span>' for i, nm in enumerate(names)) + "</div>"
    return leg + "".join(o)

# ---------- derived data ----------
GROUPS = ["Government", "Health and aged care", "Finance and super", "Telecommunications", "Energy, ports, transport",
          "Education", "Retail, consumer, tech", "Defence, legal, food, media"]
def group(s):
    s = s.lower()
    if any(k in s for k in ("defence", "legal", "food", "media")): return GROUPS[7]
    if "health" in s: return GROUPS[1]
    if "educat" in s and "government" not in s[:12] or s.startswith("education"): return GROUPS[5]
    if "government" in s and "education" in s: return GROUPS[0]
    if "government" in s: return GROUPS[0]
    if any(k in s for k in ("financ", "super", "insur")): return GROUPS[2]
    if "telecom" in s: return GROUPS[3]
    if any(k in s for k in ("critical", "energy", "aviation", "port", "postal")): return GROUPS[4]
    return GROUPS[6]

def when(x):
    m = re.match(r"^(\d{4})(?:-(\d{2})(?!\d))?(?:-(\d{2}))?", str(x["date_occurred"] or ""))
    idy = int(x["id"].split("-")[1])
    if not m: return idy + .5
    y, mo, d = int(m[1]), int(m[2] or 6), int(m[3] or 15)
    if not (1 <= mo <= 12): mo = 6
    if y < 2022: y, mo = 2022, 1
    return y + (mo - 1) / 12 + d / 365

CONF = ["government", "researcher", "self-claimed", "unattributed"]
CONF_LABEL = {"government": "Government attribution or charges", "researcher": "Credible researcher", "self-claimed": "Claimed by the actor only", "unattributed": "Unattributed"}
for x in inc:
    x["_g"], x["_t"] = group(x["sector"]), when(x)
    if "postal" in x["sector"].lower() or "post" in x["org"].lower() and "Australia Post" in x["org"]: x["_g"] = GROUPS[4]

by_conf = collections.Counter(x["attribution_confidence"] for x in inc)
by_year = collections.Counter(x["id"].split("-")[1] for x in inc)

def timeline_svg():
    w, rowh, L, R, T = 900, 46, 170, 20, 26
    h = T + rowh * len(GROUPS) + 30; pw = w - L - R
    X = lambda t: L + pw * (t - 2022) / 5.0
    o = [f'<svg viewBox="0 0 {w} {h}" role="img" style="min-width:760px">']
    for yr in range(2022, 2028):
        o.append(f'<line class="grid" x1="{X(yr):.1f}" x2="{X(yr):.1f}" y1="{T-6}" y2="{h-26}"/>')
        if yr < 2027: o.append(f'<text class="ax" x="{X(yr+.5):.1f}" y="{h-8}" text-anchor="middle">{yr}</text>')
    for gi, g in enumerate(GROUPS):
        y = T + rowh * (gi + .5)
        o.append(f'<text class="ax" x="{L-12}" y="{y+4:.1f}" text-anchor="end">{E(g)}</text><line class="grid" x1="{L}" x2="{w-R}" y1="{y+rowh/2:.1f}" y2="{y+rowh/2:.1f}"/>')
    big = sorted(inc, key=lambda x: -(x["people_affected"] or 0))
    labelled = {x["id"] for x in big[:7]}
    for x in sorted(inc, key=lambda x: -(x["people_affected"] or 0)):
        y = T + rowh * (GROUPS.index(x["_g"]) + .5); p = x["people_affected"]
        r = max(4, math.sqrt(p) / 190) if p else 4
        ci = CONF.index(x["attribution_confidence"]) + 1
        tip = f'{x["org"]} ({x["date_occurred"]}): {x["type"]}. People affected: {fmt(p) if p else "not published"}. Actor: {x["actor"] or "unknown"} [{CONF_LABEL[x["attribution_confidence"]]}]'
        cls = f"c{ci} ring" + ("" if p else " hollow")
        o.append(f'<circle class="{cls}" cx="{X(x["_t"]):.1f}" cy="{y:.1f}" r="{r:.1f}" data-tip="{E(tip)}"/>')
        if x["id"] in labelled:
            nm = x["org"].split(" (")[0].replace(" Private Ltd", "").replace("Singtel ", "").replace(" Pty Ltd", "").replace(" Financial Services", "").replace(" Ltd", "").replace(" Airways", "").replace(" Group", "")
            late = x["_t"] > 2026.5
            anchor = "end" if late else "start"
            dx = 0 if late else r + 5
            ly = y + r + 13 if late else y - r * 0.4
            o.append(f'<text class="val" x="{X(x["_t"])+dx:.1f}" y="{ly:.1f}" text-anchor="{anchor}">{E(nm)} {fmt(p)}</text>')
    o.append("</svg>")
    leg = '<div class="legend">' + "".join(f'<span><i class="sw c{i+1}"></i>{E(CONF_LABEL[c])} ({by_conf[c]})</span>' for i, c in enumerate(CONF)) + '<span><i class="sw hollowsw"></i>Number of people not published</span></div>'
    return leg + "".join(o)

def sector_conf_bars():
    w, rowh, L, R, T = 720, 30, 190, 40, 6
    h = T + rowh * len(GROUPS) + 8
    cnt = {g: collections.Counter() for g in GROUPS}
    for x in inc: cnt[x["_g"]][x["attribution_confidence"]] += 1
    order = sorted(GROUPS, key=lambda g: -sum(cnt[g].values())); mx = max(sum(c.values()) for c in cnt.values())
    o = [f'<svg viewBox="0 0 {w} {h}" role="img" style="min-width:520px">']
    for gi, g in enumerate(order):
        y = T + rowh * gi; x0 = L
        o.append(f'<text class="ax" x="{L-10}" y="{y+19}" text-anchor="end">{E(g)}</text>')
        for ci, c in enumerate(CONF):
            v = cnt[g][c]
            if not v: continue
            bw = (w - L - R) * v / mx
            o.append(f'<rect class="c{ci+1}" x="{x0+1:.1f}" y="{y+5}" width="{bw-2:.1f}" height="{rowh-10}" rx="3" data-tip="{E(g)}: {v} {E(CONF_LABEL[c].lower())}"/>')
            x0 += bw
        o.append(f'<text class="val" x="{x0+6:.1f}" y="{y+19}">{sum(cnt[g].values())}</text>')
    o.append("</svg>")
    rows = [[E(g)] + [str(cnt[g][c]) for c in CONF] + [str(sum(cnt[g].values()))] for g in order]
    return "".join(o), table(["Sector"] + [CONF_LABEL[c] for c in CONF] + ["Total"], rows)

def risk_svg():
    w, h, L, R, T, B = 720, 380, 60, 20, 16, 46
    pw, ph = w - L - R, h - T - B
    X = lambda p: L + pw * p / 100; Y = lambda i: T + ph - ph * (i - .5) / 5
    o = [f'<svg viewBox="0 0 {w} {h}" role="img" style="min-width:560px">']
    for p in range(0, 101, 20):
        o.append(f'<line class="grid" x1="{X(p):.1f}" x2="{X(p):.1f}" y1="{T}" y2="{T+ph}"/><text class="ax" x="{X(p):.1f}" y="{T+ph+16}" text-anchor="middle">{p}%</text>')
    for i in range(1, 6):
        o.append(f'<line class="grid" x1="{L}" x2="{w-R}" y1="{Y(i)+ph/10:.1f}" y2="{Y(i)+ph/10:.1f}"/><text class="ax" x="{L-10}" y="{Y(i)+4:.1f}" text-anchor="end">{i}</text>')
    o.append(f'<text class="ax" x="{L+pw/2}" y="{h-6}" text-anchor="middle">Judged likelihood in the 12 months to December 2027</text>')
    o.append(f'<text class="ax" transform="translate(14,{T+ph/2}) rotate(-90)" text-anchor="middle">Impact (1 to 5)</text>')
    seen = collections.Counter()
    for s in scen["scenarios"]:
        k = (round(s["likelihood_pct"] / 8), s["impact"]); off = seen[k]; seen[k] += 1
        cx, cy = X(s["likelihood_pct"]), Y(s["impact"]) + off * 26
        o.append(f'<circle class="s1 ring" cx="{cx:.1f}" cy="{cy:.1f}" r="12" data-tip="{E(s["id"])} {E(s["name"])}: {s["likelihood_pct"]}% likelihood, impact {s["impact"]}. Evidence: {E(s["evidence"])}"/>'
                 f'<text class="dot" x="{cx:.1f}" y="{cy+4:.1f}" text-anchor="middle">{s["id"][1:]}</text>')
    o.append("</svg>")
    return "".join(o)

LVL = {3: "Documented", 2: "Allied or claimed", 1: "Assessed", 0: ""}
def matrix_html():
    head = "<tr><th>Actor type and motive</th>" + "".join(f'<th class="rot">{E(s)}</th>' for s in matrix["sectors"]) + "</tr>"
    body = ""
    for r in matrix["rows"]:
        body += f'<tr><th scope="row">{E(r["actor"])}<small>{E(r["motive"])}</small></th>' + "".join(
            f'<td class="h{v}" data-tip="{E(r["actor"])} and {E(matrix["sectors"][i].lower())}: {E(matrix["meta"]["scale"][str(v)])}. Basis: {E(r["basis"])}">{v if v else ""}</td>' for i, v in enumerate(r["levels"])) + "</tr>"
    leg = '<div class="legend">' + "".join(f'<span><i class="sw h{k}"></i>{k} {E(matrix["meta"]["scale"][str(k)])}</span>' for k in (3, 2, 1)) + "</div>"
    return leg + f'<div class="scroll"><table class="matrix"><thead>{head}</thead><tbody>{body}</tbody></table></div>'

# ---------- stats series ----------
asd = stats["asd_annual"]; oaic = stats["oaic_ndb"]; scam = [s for s in stats["scam_losses"] if isinstance(s["year"], int)]
latest_asd = asd[-1]; latest_oaic = oaic[-1]
c_asd = bars([a["fy"].replace("20", "FY", 1) for a in asd], [[a["incidents_responded"] for a in asd]], ["Incidents"], yfmt=lambda v: f"{v:,.0f}")
t_asd = table(["Financial year", "Incidents responded to", "Cybercrime reports", "Ransomware incidents", "Critical infrastructure share"],
              [[a["fy"], f'{a["incidents_responded"]:,}', f'{a["cybercrime_reports"]:,}', a.get("ransomware_incidents") or "", (str(a["critical_infrastructure"].get("pct")) + "%") if a["critical_infrastructure"].get("pct") else ""] for a in asd])
c_oaic = bars([o["label"].replace(" 20", "|20") for o in oaic], [[o["total"] for o in oaic]], ["Notifications"], yfmt=lambda v: f"{v:,.0f}",
              tips=[f'{o["label"]}: {o["total"]} notifications' + (f', {o.get("malicious_pct") or o.get("malicious_pct_derived")}% malicious or criminal' if (o.get("malicious_pct") or o.get("malicious_pct_derived")) else "") for o in oaic], w=860)
t_oaic = table(["Half-year", "Notifications", "Malicious or criminal", "Top sector", "Status"],
               [[o["label"], o["total"], (str(o.get("malicious_pct") or o.get("malicious_pct_derived")) + "%") if (o.get("malicious_pct") or o.get("malicious_pct_derived")) else "", E(o["top_sectors"][0]["sector"]) + f' ({o["top_sectors"][0]["count"]})' if o.get("top_sectors") else "", o["status"]] for o in oaic])
c_scam = bars([str(s["year"]) for s in scam], [[s["by_type"].get("investment") for s in scam], [s["total_aud"] - s["by_type"].get("investment", 0) for s in scam]], ["Investment scams", "All other scams"], yfmt=lambda v: "$" + fmt(v))
t_scam = table(["Year", "Combined reported losses", "Investment scams", "Reports"], [[s["year"], "A$" + fmt(s["total_aud"]), "A$" + fmt(s["by_type"].get("investment")), f'{s["reports"]:,}'] for s in scam])
cost_years = [a for a in asd if a["avg_cost_per_report_aud"].get("small_business")]
c_cost = lines([a["fy"] for a in cost_years], [[a["avg_cost_per_report_aud"][k] for a in cost_years] for k in ("small_business", "medium_business", "large_business")], ["Small", "Medium", "Large"], yfmt=lambda v: "$" + fmt(v))
t_cost = table(["Financial year", "Small business", "Medium business", "Large business", "Individuals"],
               [[a["fy"]] + [("A$" + f'{a["avg_cost_per_report_aud"][k]:,}') if a["avg_cost_per_report_aud"].get(k) else "" for k in ("small_business", "medium_business", "large_business", "individual")] for a in cost_years])
c_sector, t_sector = sector_conf_bars()

# ---------- tables ----------
SCALE = {"A": "A: formal Australian attribution", "B": "B: allied attribution Australia joined", "C": "C: credible researcher", "D": "D: press or unnamed officials", "E": "E: speculation or not co-signed"}
attr_rows = [[E(a["date"]), E(a["actor"]), E(a["sponsor_state"]), E(a["activity"]), f'<span class="pill p{a["confidence"]}">{a["confidence"]}</span>', E(a["attributed_by"]) + " " + link(a["source"])]
             for a in sorted(attrs, key=lambda a: a["date"], reverse=True)]
sanc_g = collections.OrderedDict()
for s in sorted(sanc, key=lambda s: s["date"]):
    sanc_g.setdefault((s["date"], s["linked_group"]), []).append(s)
sanc_rows = [[E(d), E(g or ""), E("; ".join(x["target"] for x in v)), E(v[0]["reason"])[:260], link(v[0]["source"])] for (d, g), v in sanc_g.items()]
crim_rows = [[E(c["actor"]), E(c["category"]), E(c["model"] or ""), E("; ".join(c["au_victims"] or [])[:230]) or "none named", E(c["status_2026"] or ""), E(c["attribution_confidence"]), " ".join(link(u, str(i + 1)) for i, u in enumerate((c["sources"] or [])[:3]))] for c in crim]
EV = {"known": "pK", "inferred": "pI", "speculative": "pS"}
mis_rows = [[f'<b>{E(m["data_type"])}</b>', "<ul>" + "".join(f"<li>{E(u)}</li>" for u in m["misuse"]) + "</ul>", E("; ".join(m["likely_users"])), E(m["typical_lag"]),
             "<ul>" + "".join(f"<li>{E(u)}</li>" for u in m["documented_au_examples"][:3]) + "</ul>", "<ul>" + "".join(f"<li>{E(u)}</li>" for u in m["detection_signals"][:3]) + "</ul>",
             f'<span class="pill {EV[m["evidence_level"]]}">{E(m["evidence_level"])}</span>'] for m in misuse]
ST = {"in_the_wild": ("Seen in real attacks", "pK"), "research": ("Shown in research only", "pI"), "projected": ("Projected", "pS")}
ai_rows = [[f'<span class="pill {ST[a["status"]][1]}">{ST[a["status"]][0]}</span>', E(str(a["date"])), f'<b>{E(a["capability"])}</b>', E(a["evidence"]), E(a["au_relevance"])[:300], " ".join(link(u, str(i + 1)) for i, u in enumerate((a["sources"] or [])[:2]))]
           for a in sorted(ai, key=lambda a: (list(ST).index(a["status"]), str(a["date"])), reverse=False)]
root_rows = [[f'<b>{E(r["root_cause"])}</b>', "<ul>" + "".join(f"<li>{E(i)}</li>" for i in r["incidents"][:4]) + "</ul>", E(r["mitigation"]), E(r["essential_eight_or_framework_mapping"]), " ".join(link(u, str(i + 1)) for i, u in enumerate((r["sources"] or [])[:2]))] for r in roots]
pol_rows = [[E(p["date"]), E(p["category"]), E(p["event"]), E(p["significance"])[:260], link(p["source"])] for p in sorted(pol, key=lambda p: p["date"], reverse=True)]
inc_rows = "".join(
    f'<tr data-g="{E(x["_g"])}"><td>{E(str(x["date_occurred"]))}</td><td><b>{E(x["org"])}</b><br><small>{E(x["_g"])}</small></td><td>{E(x["type"])}</td><td class="num">{fmt(x["people_affected"]) if x["people_affected"] else "n/p"}</td>'
    f'<td>{E(x["vector_summary"] or "")[:220]}</td><td>{E(x["actor"] or "")[:120]}<br><span class="pill q{CONF.index(x["attribution_confidence"])+1}">{E(CONF_LABEL[x["attribution_confidence"]])}</span></td>'
    f'<td>{E(x["outcome"] or "")[:240]}</td><td>{" ".join(link(u, str(i+1)) for i, u in enumerate((x["sources"] or [])[:3]))}</td></tr>'
    for x in sorted(inc, key=lambda x: -x["_t"]))
scen_rows = [[f'<b>{s["id"]}</b>', f'<b>{E(s["name"])}</b><br><small>{E(s["path"])}</small>', E(s["actor"]) + f'<br><small>Motive: {E(s["motive"])}</small>', E(s["data_used"]),
              f'<span class="big">{s["likelihood_pct"]}%</span>', f'<span class="big">{s["impact"]}</span>', E(s["precedent"]) + f'<br><small>Evidence: {E(s["evidence"])}</small>',
              "<ul>" + "".join(f"<li>{E(i)}</li>" for i in s["indicators"]) + "</ul>", "<ul>" + "".join(f"<li>{E(i)}</li>" for i in s["mitigations"]) + "</ul>"] for s in scen["scenarios"]]
hyp = "".join(
    f'<div class="hyp"><div class="hyphead"><span class="big">{h["probability_pct"]}%</span><b>{E(h["hypothesis"])}</b></div><div class="meter"><i style="width:{h["probability_pct"]}%"></i></div>'
    f'<div class="cols2"><div><h5>Points for</h5><ul>{"".join(f"<li>{E(p)}</li>" for p in h["for"])}</ul></div><div><h5>Points against</h5><ul>{"".join(f"<li>{E(p)}</li>" for p in h["against"])}</ul></div></div>'
    f'<p class="note">Would change this view: {E(h["would_change_view"])}.</p></div>' for h in scen["wave_hypotheses"])
expo_rows = [[E(c["case"]), f'{c["mean_breaches"]:.1f}'] + [f'<div class="inbar"><i style="width:{c[k]*100:.0f}%"></i><span>{c[k]*100:.0f}%</span></div>' for k in ("p_at_least_1", "p_at_least_2", "p_at_least_3", "p_at_least_4")] for c in expo["cases"]]
rv_rows = [[E(str(r["year"])), str(r["au_victims_count"]) if r["au_victims_count"] else "not found", link(r["source"]), E(r["caveat"] or "")] for r in rvol]
sectors_btn = "".join(f'<button type="button" data-f="{E(g)}">{E(g)}</button>' for g in GROUPS)
big2026 = sum(1 for x in inc if x["id"].startswith("AU-2026"))

def tile(v, l, s): return f'<div class="tile"><div class="tv">{v}</div><div class="tl">{l}</div><div class="ts">{s}</div></div>'
tiles = "".join([
    tile(f'{latest_asd["incidents_responded"]:,}', "incidents ASD responded to in FY2025-26", "Up 20% on the year before"),
    tile(str(latest_oaic["total"]), "data breach notifications, January to June 2026", f'{latest_oaic["breaches_over_1m"]} breaches of more than 1 million people, up from 4'),
    tile("A$2.18b", "reported scam losses in 2025", "Up 7.8%; investment scams A$838m"),
    tile(f'{by_conf["unattributed"]} of {len(inc)}', "catalogued incidents have no public attribution", f'Only {by_conf["government"]} rest on government attribution or charges'),
    tile("22%", "of Commonwealth entities meet Essential Eight Maturity Level 2", "Mandated since 2022; 34% for multi-factor authentication"),
    tile("~A$10m", "in cyber-specific court penalties since 2022", "Optus and Medibank cases still unresolved"),
])

# ---------- defensive AI section ----------
dai = D("defensive_ai")
RD = {"deployed": ("In use", "pK"), "piloted": ("Limited preview", "pI"), "research": ("Research only", "pS")}
def rpill(r): return f'<span class="pill {RD[r][1]}">{RD[r][0]}</span>'
dai_ev_rows = [[f'<b>{E(e["area"])}</b>', rpill(e["readiness"]), E(e["finding"]), E(e["caveat"]), " ".join(link(u, str(i + 1)) for i, u in enumerate(e["sources"]))] for e in dai["evidence"]]
def hbars(items, w=720):
    """Horizontal bars for a few long-labelled values, in percent."""
    rh, L, R = 46, 8, 60
    h = rh * len(items) + 8; pw = w - L - R
    o = [f'<svg viewBox="0 0 {w} {h}" role="img" style="min-width:420px">']
    for i, it in enumerate(items):
        y = 4 + i * rh; bw = pw * it["missed_pct"] / 100
        o.append(f'<text class="ax" x="{L}" y="{y+13}">{E(it["label"])}</text>'
                 f'<rect class="s1" x="{L}" y="{y+19}" width="{max(bw,2):.1f}" height="16" rx="3" data-tip="{E(it["label"])}: {it["missed_pct"]}% of attack alerts missed"/>'
                 f'<text class="val" x="{L+bw+8:.1f}" y="{y+32}">{it["missed_pct"]}%</text>')
    o.append("</svg>")
    return "".join(o)
dai_triage = figure("Share of real attack alerts missed by AI triage, by agent design", hbars(dai["triage_chart"]),
    'Lower is better. One replayed enterprise attack dataset, research setting, not tested on Australian data. Source: ' + link("https://www.alphaxiv.org/abs/2610.10608", "arXiv 2610.10608") + ".",
    table(["Design", "Attack alerts missed"], [[E(t["label"]), f'{t["missed_pct"]}%'] for t in dai["triage_chart"]]))
dai_move_rows = [[f'<b>{m["id"]}</b>', f'<b>{E(m["name"])}</b><br><small>{E(m["what"])}</small>', E(m["closes"]), E(", ".join(m["scenarios"])), E(m["owner"]), E(m["horizon"]), rpill(m["readiness"])] for m in dai["moves"]]
SN = {s["id"]: s["name"] for s in scen["scenarios"]}
def dai_matrix():
    head = "<tr><th>Move</th>" + "".join(f'<th class="rot" data-tip="{E(sid)} {E(SN[sid])}">{sid}</th>' for sid in SN) + "</tr>"
    body = ""
    for m in dai["moves"]:
        body += f'<tr><th scope="row">{m["id"]} {E(m["name"])}</th>' + "".join(
            (f'<td class="h3" data-tip="{m["id"]} {E(m["name"])} helps against {sid} {E(SN[sid])}">●</td>' if sid in m["scenarios"] else '<td class="h0"></td>') for sid in SN) + "</tr>"
    uncovered = [sid for sid in SN if not any(sid in m["scenarios"] for m in dai["moves"])]
    note = ('<p class="note">Scenario names: ' + "; ".join(f"{sid} {E(n)}" for sid, n in SN.items()) + "." +
            (f' No move maps to {", ".join(uncovered)}: AI adds little there and the fundamentals below carry the load.' if uncovered else "") + " The mapping is analyst judgement.</p>")
    return f'<div class="scroll"><table class="matrix"><thead>{head}</thead><tbody>{body}</tbody></table></div>' + note
dai_notfixed = "".join(f"<li>{E(x)}</li>" for x in dai["not_fixed_by_ai"])
dai_score = table(["Measure", "Now", "Target for 2028"], [[f'<b>{E(x["measure"])}</b>', E(x["now"]), E(x["target_2028"])] for x in dai["scorecard"]])

CSS = open(os.path.join(HERE, "report.css")).read()
JS = open(os.path.join(HERE, "report.js")).read()
BODY = open(os.path.join(HERE, "report_body.html")).read()
ctx = dict(
    tiles=tiles, timeline=figure("Major incidents by sector, 2022 to December 2026. Circle area shows people affected; colour shows how firm the attribution is",
        timeline_svg(), f"{len(inc)} incidents from the catalogue. {big2026} fall in 2026, partly because recent smaller incidents are easier to find than older ones, so do not read the 2026 count as a like-for-like rise. Hover or tap a circle for detail."),
    c_asd=figure("Cyber security incidents ASD responded to, by financial year", c_asd, "Source: ASD Annual Cyber Threat Reports. Categorisation changed in FY2025-26 and FY2019-20 used a broader count, so compare adjacent years with care.", t_asd),
    c_oaic=figure("Data breach notifications to the OAIC, by half-year", c_oaic, "Source: OAIC Notifiable Data Breaches reports. July to December 2025 comes from third-party analysis of the OAIC dataset (670; other sources give 662 or 673). Totals are revised later.", t_oaic),
    c_scam=figure("Combined reported scam losses by calendar year", c_scam, "Source: National Anti-Scam Centre and ACCC Targeting Scams reports. The 2021 figure is measured; 2022 is as restated in the 2023 report, and contributors to the combined dataset changed, so the 2021 to 2022 step is overstated.", t_scam),
    c_cost=figure("Average self-reported cost of cybercrime per report, by business size", c_cost, "Source: ASD Annual Cyber Threat Reports. Self-reported and unverified. The large-business average swings with a small number of large reports.", t_cost),
    c_sector=figure("Catalogued incidents by sector and firmness of attribution", '<div class="legend">' + "".join(f'<span><i class="sw c{i+1}"></i>{E(CONF_LABEL[c])}</span>' for i, c in enumerate(CONF)) + "</div>" + c_sector, "Counts reflect what was publicly reported and found, not total incidents. ASD data shows government entities report the most incidents (48% in FY2025-26), which reflects reporting duties as much as targeting.", t_sector),
    matrix=matrix_html(), risk=figure("Ten scenarios by judged likelihood and impact", risk_svg(), "Numbers match the scenario table below. Positions are analyst judgements, not measurements. Dots sharing a cell are offset vertically."),
    attr=table(["Date", "Actor", "State", "Activity", "Grade", "Who said so"], attr_rows), sanc=table(["Date", "Linked to", "Sanctioned", "Reason", ""], sanc_rows),
    crim=table(["Actor", "Type", "Model", "Australian victims named", "Status in 2026", "Basis", "Sources"], crim_rows), rv=table(["Period", "Australian count", "Source", "Caveat"], rv_rows),
    misuse=table(["Data type", "How it is misused", "Who uses it", "Lag", "Australian evidence", "Signals to watch", "Evidence"], mis_rows, "wide"),
    ai=table(["Status", "Date", "Capability", "Evidence", "Relevance to Australia", "Sources"], ai_rows, "wide"),
    roots=table(["Root cause", "Where it showed up", "Fix", "Framework", "Sources"], root_rows, "wide"), pol=table(["Date", "Type", "Event", "Why it matters", ""], pol_rows),
    scen=table(["", "Scenario", "Actor", "Data or access used", "Likelihood", "Impact", "Precedent", "Early indicators", "Mitigations"], scen_rows, "wide"),
    hyp=hyp, expo=table(["Case", "Average breaches per adult", "In at least 1", "At least 2", "At least 3", "At least 4"], expo_rows), inc_rows=inc_rows, sectors_btn=sectors_btn,
    n_inc=str(len(inc)), n_unattr=str(by_conf["unattributed"]), n_gov=str(by_conf["government"]), n_self=str(by_conf["self-claimed"]), n_res=str(by_conf["researcher"]), repo=REPO,
    dai_ev=table(["Area", "Readiness", "What the evidence shows", "Caveat", "Sources"], dai_ev_rows, "wide"), dai_triage=dai_triage,
    dai_moves=table(["", "Move", "Gap it closes", "Scenarios", "Who would lead", "Timing", "Readiness"], dai_move_rows, "wide"), dai_matrix=dai_matrix(), dai_notfixed=dai_notfixed, dai_score=dai_score,
    grades=" ".join(f'<span class="pill p{k}">{E(v)}</span>' for k, v in SCALE.items()),
)
for k, v in ctx.items(): BODY = BODY.replace("{{" + k + "}}", v)
left = re.findall(r"\{\{\w+\}\}", BODY)
assert not left, left
page = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Australian cyber threat assessment</title>
<meta name="claude:search" content="An open-source threat assessment of cyber attacks on Australia from 2022 to December 2026. It shows an incident timeline, official statistics charts, an actor and sector matrix, scenario tables, data misuse pathways, a defensive AI strategy and recommendations for authorities and defenders. A long visual report with filterable tables and hover detail on charts.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;500;600&family=Source+Serif+4:opsz,wght@8..60,600&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>{BODY}<div id="tip" role="status"></div><script>{JS}</script></body></html>"""
out = os.path.join(ROOT, "report", "cyber-australia-report.html")
open(out, "w").write(page)
print("wrote", out, len(page) // 1024, "KB")
