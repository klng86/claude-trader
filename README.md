# claude-trader

A trading log and research repo for one goal: grow a **$50,000 USD** base portfolio with no extra cash added:

| Milestone | Target | Deadline | What it takes |
|---|---|---|---|
| Phase 1 | **$120,000 USD** | 31 Dec 2026 | +140% in 31 trading days |
| Phase 2 | **NZD 5,000,000** (≈ USD 2.75M at 1.817 USD/NZD on 17 Nov 2026) | 31 Dec 2031 | 22.9× from $120k, about 87% a year |

> ⚠️ **Paper trading only, on Alpaca.** No orders are placed, changed or cancelled on Interactive Brokers (IBKR) or any live-money account. The Alpaca paper account holds $100,000; the plan trades only a $50,000 sleeve of it.

## Status (updated 31 Dec 2026, 11:15 pm SGT)

- **Phase 1 position: OPEN ✅ (rotated 28 Dec)**
  - Long **235 × QQQ 31-Dec-2026 685/690** bull call spreads at a **$0.78** net debit ($18,330). About **$8,618** of the sleeve is in cash.
  - Replaced 120 × SPY 740/750 (bought 16 Dec at $0.14, sold 28 Dec at $2.15 for +$24,120). That had replaced 60 × SPY 750/770 (17 Nov at $7.91, closed 16 Dec at $0.05).
- **Payoff:** if QQQ ≥ 690 on 31 Dec (+2.0% from 676.8), the sleeve is worth **≈ $126,118**.
  - Breakeven: QQQ 685.78. Maximum loss: $18,330 (the sleeve keeps ≈ $8.6k).
  - **31 Dec, Phase 1 ended: target missed.** QQQ 665.5 at the last check. Short 690C bought back at $0.01; the long 685C expires worthless (or sells for ≈ $470). **Sleeve ≈ $8.4k (−83%); account $58.3k (−41.7%).** Phase 2 (Case B) begins: weekly Monday check-ins from 4 Jan 2027, milestones $30k → $120k by end-2027.
  - **31 Dec (pre-market):** QQQ 666 pre-market needs +3.6% today, so Phase 1 is set to miss; the sleeve should settle at ≈ $8.6k. **Post-mortem and Phase 2 rule changes** are in `STRATEGY.md` (market-implied odds lead, tranches, early exit or roll, banking gains, pre-close checks in expiry weeks, milestones $30k → $120k).
  - **30 Dec:** QQQ 676.43. The spread exits at $0.17 at the natural price, so the sleeve is ≈ **$12.6k**. Odds of QQQ ≥ 690 at tomorrow's close: **≈ 3%** (market). The rotation test says **hold**; tomorrow's 10:15 am US Eastern check is the last chance before the bell.
  - **29 Dec:** QQQ 678.35. The spread exits at $0.85 at the natural price, so the sleeve is ≈ **$28.6k**. Odds of QQQ ≥ 690: **11%** (market) to 24–33% (models). The rotation test says **hold**. The 28 Dec switch is ≈ +$7.5k against keeping SPY 740/750.
  - **28 Dec: ROTATED to QQQ 685/690.** The rotation test flagged QQQ 685/690 at +5.7 / +8.1 points over holding SPY 740/750, and market-implied odds agreed. Closed SPY 740/750 × 120 at a $2.15 credit; bought **235 × QQQ 31-Dec 685/690 for a $0.78 net debit** (legged in, long first). **Sleeve: spread + ≈ $8.6k cash. If QQQ ≥ 690 on 31 Dec, the sleeve ≈ $126k.** Odds ≈ 13% (market) to 20–26% (models). Take-profit at a spread of $4.61 or more.
  - **24 Dec (Christmas Eve half-day):** SPY **739.9**, at the long strike. The spread exits at $3.32 at the natural price, so the sleeve is ≈ **$41.0k (−18%)**. Odds of reaching the goal: **29–32%** (fair ceiling 34.2%). The rotation test says **hold**. The weekly scorecard says holding beat every past alternative; no recalibration.
  - **Phase 2 operating plan** drafted in `STRATEGY.md` (Case A: hit; Case B: missed).
- **Weekly scorecard (18 Dec):** in all 16 graded decisions the actual path beat the rejected alternative. The 16 Dec switch to 740/750 has added about $9.3k compared with keeping 750/770. No change to the rules.
- **16 Dec main check:** the rotation began on a false signal caused by a bad IWM quote. The IWM order never filled. I re-ran the search on fresh quotes and moved into the better SPY spread. A new automatic quote-sanity filter (rule 2e) now rejects that kind of quote. Details are in the [journal](journal/JOURNAL.md).
- **15 Dec main check (new low-odds rule 2d):** SPY 694.1. Sleeve **≈ $2.8k (−94%)**. Odds of reaching the goal: under 1.5%.
  - The best alternative adds only about 0.3 points (the fair ceiling is 2.3%), so **hold**. Phase 2 plan in progress.
- **10 Dec main check (CPI day):** SPY 717.3. Spread worth $0.96 at exit; sleeve **≈ $8.3k (−83%)**. Odds of reaching the goal: about 4–8%.
  - Best alternative: SPY 755/760, +3.7 to +4.1 points better, so **hold**.
- **9 Dec (via Composio, paper account PA3U4098Z):** SPY 725.4. Spread worth $2.09 at exit; sleeve **≈ $15.1k (−70%)**. Odds of reaching the goal: about 8–13%.
  - Best alternative: IWM 285/290, +4.6 to +6.4 points better, **just under the bar**. **Hold.**
- **8 Dec main check (rescue review, SPY/QQQ/IWM):** SPY 721.8. Spread worth $1.91 at exit; sleeve **≈ $14.0k (−72%)**. Odds of reaching the goal: about 6–12%.
  - Best alternative: IWM 285/290, +2.6 to +4.5 points better, **failing the 5-point bar**. **Hold.**
  - Positions intact; no open orders.
- **Account:** Alpaca paper, opened 17 Nov after the connector was reconnected (earlier attempts were rejected with HTTP 403). See the [journal](journal/JOURNAL.md).

## Monitoring

- **Phase 1 (until 31 Dec 2026):** two weekday check-ins (times while US clocks are on standard time):
  - **9:40 pm SGT (8:40 am US Eastern), pre-market prep:**
    - Read-only. Covers the 8:30 am US economic data, the news and SPY's pre-market price.
    - Writes "Today's plan" with price triggers.
  - **11:15 pm SGT (10:15 am US Eastern), main check:**
    - Uses live option prices after the opening swings settle.
    - Carries out the plan and the risk rules, then journals and pushes.
- **Phase 2:** the check-in moves to weekly or monthly, set when Phase 1 ends.
- The standing rules in [CLAUDE.md](CLAUDE.md) apply to every check-in. Above all: **no trading on IBKR.**

## Odds of hitting the targets

From `sim/goal_odds.py`: 200,000 Monte Carlo paths, block-bootstrapped from SPY daily returns for Sep 2021 to Nov 2026. That period averaged about 15% a year, so these odds lean optimistic.

| | Chance of hitting target | Chance of a big loss |
|---|---|---|
| Phase 1 with leverage only (1–5× SPY) | ~0% | low |
| **Phase 1 with the all-in 750/770 call spread** | **32.8%** | 51% chance of ending below $25k |
| Ceiling for any fairly priced bet (start ÷ goal) | 41.7% | — |
| Phase 2 from $120k, 4× leveraged S&P | ~4% | ~2% chance of losing 90%+ |
| **Both goals combined** | **~1–1.5%** | — |

No strategy can guarantee these targets. The plan aims for the highest achievable probability and states the risk of ruin openly.

## The plan, in brief

- **Phase 1 (to 31 Dec 2026):** one concentrated, defined-risk bet, sized so that a win lands exactly on $120k.
  - Hold to expiry.
  - Close early only if the spread is worth $19.50 or more.
  - Close before expiry if SPY ends between 750 and 770, to avoid assignment trouble.
  - No averaging down and no rolling.
- **Phase 2 (2027–2031):** compound the account.
  - About 70% in 2.5–3× leveraged index exposure (UPRO/TQQQ or deep-in-the-money LEAPS).
  - About 30% in catalyst-driven option spreads, with no more than 5% of the account in any one trade.
  - Cut leverage to 1× after a 35% drawdown.
- **Yearly checkpoints (USD):**

  | End of | 2027 | 2028 | 2029 | 2030 | 2031 |
  |---|---|---|---|---|---|
  | Target | $225k | $420k | $790k | $1.47M | $2.75M |

  Missing two checkpoints in a row means switching to a de-risked plan.

Full details are in [STRATEGY.md](STRATEGY.md).

## Repo layout

| Path | Contents |
|---|---|
| `STRATEGY.md` | Full plan, trade setup, risk rules and the safer alternative |
| `journal/JOURNAL.md` | Running log of every decision, order, fill and lesson |
| `sim/goal_odds.py` | Monte Carlo of the odds for both goals |
| `sim/rotation_check.py` | Daily stay-or-switch test on a saved quote snapshot |
| `sim/decision_scorecard.py` | Weekly hindsight grading of every stay-or-switch decision |
| `data/decisions.csv` | Log of each day's stay-or-switch decision |
| `data/quotes/` | Saved option quote snapshots, one per main check |
| `sim/goal_odds_output.txt` | Output of the latest simulation run |
| `data/spy_daily.csv` | SPY daily closes, Sep 2021 to Nov 2026, from Alpaca |

## Reproduce the simulation

The script needs Python 3 and numpy. Run it from the repo root:

```bash
python3 sim/goal_odds.py
```

## Data sources

- **Prices and option chains:** Alpaca market data
- **VIX history:** Equibles
- **USD/NZD rate:** Alpha Vantage

---
*Analysis and simulated trading only. This is not financial advice. Options can expire worthless.*
