"""Retrospective scorecard: grade each past stay-or-switch decision.

For every row in data/decisions.csv, compare what the sleeve is worth today on the
path actually taken (hold the 750/770) with what it would be worth had the best
alternative been bought that day (exit the current spread at the natural price,
buy the alternative at the natural price, keep any leftover cash).

Usage: python3 sim/decision_scorecard.py data/quotes/<latest snapshot>.json
Values today use quote mids. Rows whose strikes are missing from today's snapshot are skipped.
"""
import csv, json, sys

today = json.load(open(sys.argv[1]))
q = {int(k): v for k, v in today["q"].items()}
mid = lambda k: (q[k][0] + q[k][1]) / 2
cur = today["cur"]
hold_now = cur["qty"] * 100 * (mid(cur["long"]) - mid(cur["short"])) + cur["cash"]

print(f"Scored against {sys.argv[1]} (SPY {today['spot']})")
print(f"Path taken (hold {cur['long']}/{cur['short']} x{cur['qty']}): ${hold_now:,.0f}\n")
print(f"{'date':10s} {'alternative':16s} {'signal':6s} {'alt worth now':>13s} {'vs hold':>9s}  verdict")
net = 0
for r in csv.DictReader(open("data/decisions.csv")):
    k1, k2, n, deb = int(r["alt_long"]), int(r["alt_short"]), int(r["alt_qty"]), float(r["alt_debit"])
    if k1 not in q or k2 not in q:
        print(f"{r['date']:10s} strikes not in today's snapshot, skipped"); continue
    snap = json.load(open(r["snapshot"]))
    sq = {int(k): v for k, v in snap["q"].items()}
    c = snap["cur"]
    exit_cash = c["qty"] * 100 * (sq[c["long"]][0] - sq[c["short"]][1]) + c["cash"]
    alt_now = n * 100 * (mid(k1) - mid(k2)) + exit_cash - n * 100 * deb
    diff = alt_now - hold_now
    verdict = "hold was right" if diff <= 0 else "switch would have been better"
    print(f"{r['date']:10s} {k1}/{k2} x{n:<7d} {r['signal']:6s} {alt_now:13,.0f} {diff:+9,.0f}  {verdict}")
print("\nNote: hindsight on one price path. Use it to check the 5-point rule is calibrated, not to chase.")
