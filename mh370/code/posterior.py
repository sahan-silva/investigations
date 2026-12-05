"""Weight straight-track fits over speed, path type and BFO bias by goodness of fit
to get an endpoint distribution on the 7th arc. Output: posterior.json"""
import sys, os, json
here = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(here, 'fit.py')).read().split('out={}')[0])

def resid_b(x, mode, v, bias):
    lat0, lon0, trk = x; r = []
    for u, b, bf, st in obs:
        t = T(u); d = v*1.852*(t-T0)
        la, lo, tk = (gc if mode == 'gc' else rhumb)(lat0, lon0, trk, d)
        p = geo2ecef(la, lo, H); ps, _ = sat(t); rr = np.linalg.norm(ps-p)
        r.append((rr-rng(b, t))/(9.3 if u.startswith('00:19') else 7.3))
        if not u.startswith('00:19'): r.append((bfo(la, lo, H, v, tk, 0, t, st, bias)-bf)/7.0)
    return np.array(r)

rows = []
for bias in [150.0, 152.5]:
    for mode in ['gc', 'rhumb']:
        for v in np.arange(450, 506, 5):
            best = None
            for la0 in [-2, 1, 3]:
                for trk in [178, 186]:
                    s = least_squares(resid_b, [la0, 94, trk], args=(mode, v, bias), bounds=([-15, 85, 120], [15, 105, 250]))
                    if best is None or s.cost < best.cost: best = s
            ep = endpoint([*best.x, v], mode)
            rows.append(dict(bfo_bias=bias, path=mode, gs_kt=float(v), chi2=float(2*best.cost), end_lat=float(ep[0]), end_lon=float(ep[1])))
w = np.array([np.exp(-r['chi2']/2) for r in rows]); w /= w.sum()
lat = np.array([r['end_lat'] for r in rows]); lon = np.array([r['end_lon'] for r in rows])
o = np.argsort(lat); cw = np.cumsum(w[o]); q = lambda p: float(lat[o][np.searchsorted(cw, p)])
res = dict(mean=[float((w*lat).sum()), float((w*lon).sum())], q05_q50_q95=[q(.05), q(.5), q(.95)], rows=rows)
print(json.dumps({k: res[k] for k in ['mean', 'q05_q50_q95']}))
json.dump(res, open('posterior.json', 'w'), indent=1)
