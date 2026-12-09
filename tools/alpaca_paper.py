"""Minimal Alpaca client for when the Alpaca MCP connector is signed out.

PAPER ONLY: the trading base URL is hard-coded to paper-api.alpaca.markets and the
client refuses any other trading host (CLAUDE.md guardrail). Market data comes from
data.alpaca.markets. No keys live here: the environment's network secrets add the
APCA-API-KEY-ID and APCA-API-SECRET-KEY headers to requests for those hosts.

Usage:
  python3 tools/alpaca_paper.py clock|account|positions|orders
  python3 tools/alpaca_paper.py stock SPY,QQQ
  python3 tools/alpaca_paper.py optquotes SPY261231C00750000,SPY261231C00770000
"""
import json, sys, urllib.request

TRADING = "https://paper-api.alpaca.markets"
DATA = "https://data.alpaca.markets"
assert TRADING == "https://paper-api.alpaca.markets", "paper trading only"

def call(base, path, method="GET", body=None):
    req = urllib.request.Request(base + path, method=method,
                                 data=json.dumps(body).encode() if body is not None else None,
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.load(r)

def place_mleg(qty, limit_price, legs, client_order_id):
    """Multi-leg option order on the PAPER account. legs: [{symbol, side, ratio_qty, position_intent}]"""
    return call(TRADING, "/v2/orders", "POST", {
        "order_class": "mleg", "qty": str(qty), "type": "limit", "limit_price": str(limit_price),
        "time_in_force": "day", "legs": legs, "client_order_id": client_order_id})

if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd in ("clock", "account", "positions"):
        out = call(TRADING, f"/v2/{cmd}")
    elif cmd == "orders":
        out = call(TRADING, "/v2/orders?status=open&nested=true")
    elif cmd == "stock":
        out = call(DATA, f"/v2/stocks/snapshots?symbols={sys.argv[2]}")
    elif cmd == "optquotes":
        out = call(DATA, f"/v1beta1/options/quotes/latest?symbols={sys.argv[2]}&feed=opra")
    else:
        sys.exit("unknown command")
    print(json.dumps(out, indent=1))
