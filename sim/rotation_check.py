"""Rotation check: hold the current call spread vs exit (at natural) and re-deploy into
the best Dec-31 call spread, on the same or another underlying, sized so a win lands at >= $120k.

Usage:
  python3 sim/rotation_check.py data/quotes/<SPY snapshot>.json [data/quotes/<QQQ or IWM snapshot>.json ...]
Primary snapshot (current position): {"spot","days","cur":{long,short,qty,cash},"q":{strike:[bid,ask]}}
  plus optional "underlying"/"returns" when the holding is not SPY (added 28 Dec, holding moved to QQQ).
Extra snapshots add "underlying" and "returns" (CSV of daily closes), e.g. "QQQ", "data/qqq_daily.csv".
Liquid $5 strikes only; fills at the natural price. Two models per underlying:
block bootstrap of its own 2021-26 daily returns, and lognormal at 18%/21% vol scaled by
the underlying's realised vol relative to SPY's.
"""
import csv, json, sys
import numpy as np
from math import log, sqrt
from statistics import NormalDist

GOAL = 120_000
rng = np.random.default_rng(1)

def rets(path):
    c = np.array([float(r["close"]) for r in csv.DictReader(open(path))])
    return c[1:] / c[:-1] - 1

spy_r = rets("data/spy_daily.csv")
spy_vol = spy_r[-252:].std() * sqrt(252)

class Model:
    def __init__(self, spot, days, r):
        self.S, self.d, n, b = spot, days, 200_000, 10
        nb = -(-days // b)
        st = rng.integers(0, len(r) - b, (n, nb))
        self.ST = spot * np.prod(1 + r[(st[..., None] + np.arange(b)).reshape(n, -1)[:, :days]], axis=1)
        self.scale = (r[-252:].std() * sqrt(252)) / spy_vol
        self.T = days / 252
    def boot(self, k): return float(np.mean(self.ST >= k))
    def ln(self, k, v): return 1 - NormalDist().cdf(log(k / self.S) / (v * self.scale * sqrt(self.T)))

def clean(q, tol=0.01):
    """Quote sanity filter (added 16 Dec): drop strikes whose mid breaks monotonicity or
    convexity against both neighbours (i.e. the mid sits above the straight line between the
    neighbouring strikes' mids), iterating until clean. Also drop the top quoted strike, which
    has no upper neighbour to validate it (the 16 Dec IWM 280C bad quote was the top strike)."""
    q = dict(q)
    while True:
        ks = sorted(q); mid = {k: (q[k][0] + q[k][1]) / 2 for k in ks}; bad = None
        for i in range(1, len(ks) - 1):
            a, k, b = ks[i-1], ks[i], ks[i+1]
            interp = mid[a] + (mid[b] - mid[a]) * (k - a) / (b - a)
            if mid[k] > interp + tol or mid[k] > mid[a]:
                bad = k; break
        if bad is None: break
        del q[bad]
    if q: del q[max(q)]
    return q

def implied(q, k):
    """Market-implied P(S_T >= k) from the call-price slope, (C(k-5) - C(k+5)) / 10, on mids
    (added 31 Dec after Phase 1: the models overstated short-dated odds ~5x vs option prices)."""
    if k - 5 not in q or k + 5 not in q: return None
    mid = lambda x: (q[x][0] + q[x][1]) / 2
    return max(0.0, (mid(k - 5) - mid(k + 5)) / 10)

main = json.load(open(sys.argv[1]))
GOAL = main.get("goal", GOAL)  # Phase 2 milestones (e.g. 30000) override the $120k default
cur, d = main["cur"], main["days"]
q0 = {int(k): v for k, v in main["q"].items()}
exit_cash = cur["cash"] + (cur["qty"] * 100 * (q0[cur["long"]][0] - q0[cur["short"]][1]) if cur["qty"] else 0)
u0 = main.get("underlying", "SPY")
m0 = Model(main["spot"], d, rets(main["returns"]) if "returns" in main else spy_r)
hold = (m0.boot(cur["short"]), m0.ln(cur["short"], .18), m0.ln(cur["short"], .21)) if cur["qty"] else (0.0, 0.0, 0.0)
print(f"{u0} {main['spot']}  days {d}  exit value (natural) ${exit_cash:,.0f}  fair ceiling {exit_cash/GOAL:.1%}")
mi_hold = implied(clean(q0), cur["short"]) if cur["qty"] else 0.0
fmt = lambda v: "n/a" if v is None else f"{v:.1%}"
print(f"goal ${GOAL:,.0f}")
print(f"HOLD {u0} {cur['long']}/{cur['short']}: boot {hold[0]:.1%}  ln18 {hold[1]:.1%}  ln21 {hold[2]:.1%}  mkt {fmt(mi_hold)}")

books = [(u0, main, m0)]
for path in sys.argv[2:]:
    s = json.load(open(path))
    books.append((s["underlying"], s, Model(s["spot"], d, rets(s["returns"]))))

rows = []
for und, snap, m in books:
    raw = {int(k): v for k, v in snap["q"].items()}
    q = clean(raw)
    if set(raw) - set(q): print(f"  {und}: excluded strikes {sorted(set(raw) - set(q))} (quote sanity)")
    for k1 in q:
        for k2 in q:
            w = k2 - k1
            if w < 5 or w > 30: continue
            deb = q[k1][1] - q[k2][0]
            if deb <= 0 or w - deb <= 0: continue
            nmin = int(np.ceil((GOAL - exit_cash) / (100 * (w - deb))))
            if nmin * deb * 100 > exit_cash: continue
            rows.append((m.boot(k2), m.ln(k2, .18), m.ln(k2, .21), und, k1, k2, deb, nmin, implied(q, k2)))
rows.sort(key=lambda x: -min(x[0], x[1]))
low = hold[1] < 0.05
print("Best alternatives (rule: " + ("LOW-ODDS: >= 2x hold AND >= +1pp on BOTH boot and ln18" if low else ">= +5pp on BOTH boot and ln18") + "; AND market-implied >= +3pp (rule 2f)):")
for x in rows[:8]:
    if low:
        ok = all(x[i] >= 2 * hold[i] and x[i] - hold[i] >= .01 for i in (0, 1))
    else:
        ok = x[0] - hold[0] >= .05 and x[1] - hold[1] >= .05
    tag = "-"
    if ok:
        if x[8] is None or mi_hold is None: tag = "MODELS-ONLY (check market-implied by hand)"
        elif x[8] - mi_hold >= .03: tag = "ROTATE"
        else: tag = "- (market-implied disagrees)"
    print(f"  {x[3]} {x[4]}/{x[5]} debit {x[6]:.2f} x{x[7]}: boot {x[0]:.1%} ln18 {x[1]:.1%} ln21 {x[2]:.1%} mkt {fmt(x[8])}  {tag}")
