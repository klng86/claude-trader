# Trading Journal

Rules for this account:
- **Paper trading only, on Alpaca.** Never place, modify or cancel orders on IBKR (read-only at most).
- The Alpaca paper account starts at $100,000. The plan trades only a **$50,000 sleeve** of it, as the base portfolio.
- Each entry records date (NZ/US), what happened, the numbers, and the decisions made.

---

## 2026-11-17 — Kick-off

**Goals set by the user**
- $50k → **$120k USD by 31 Dec 2026** (+140% in 31 trading days).
- → **NZD 5M by 31 Dec 2031**, which is about USD 2.75M at USD/NZD 1.817 (the rate on 17 Nov 2026).
- No new cash added; growth must come from trading.

**Market snapshot (16 Nov close)**
- SPY 739.95 (fell 1.9% on the day from 754.27)
- QQQ 661.80
- VIX 19.3 (it spiked to 28 on 5 Nov)
- SPY Dec-31 options: implied volatility around 15% near the money

**Feasibility analysis** (`sim/goal_odds.py`, results in `sim/goal_odds_output.txt`)
- Leverage alone (1–5× SPY) has a ~0% chance of +140% in 6 weeks.
- The best trade found is an all-in SPY 31-Dec 750/770 bull call spread: **32.8% chance of hitting $120k, 51% chance of ending below $25k.**
- The ceiling for a fairly priced bet is start ÷ goal = 41.7%.
- Goal 2 from $120k with 4× leverage: ~4%. Both goals combined: ~1–1.5%.
- I told the user plainly that the goals cannot be guaranteed. The user chose to proceed with the paper trade.

**Phase 1 trade plan**
- BUY 60 × (SPY261231C00750000 / SPY261231C00770000) bull call spread, limit net debit $8.33, total $49,980.
- Quotes on 16 Nov: 750C ask 13.38, 770C bid 5.05; mids 13.345 and 5.105, so mid debit ≈ 8.24.
- Maximum value 60 × $2,000 = **$120,000** if SPY ≥ 770 at expiry. Maximum loss is the debit paid.
- Management rules (see STRATEGY.md):
  - Hold to expiry.
  - Close early only if the spread is worth ≥ $19.50.
  - Close before the 31 Dec close if SPY is between 750 and 770 (assignment risk).
  - No averaging down and no rolling.

**Execution log**
- 2026-11-16 19:50 ET (market closed):
  - Submitted the multi-leg limit order (client id `phase1-spy-750-770-cs-20261117`). **Rejected: HTTP 403 "request is forbidden" (code 40310000).**
  - A 1-contract single-leg diagnostic order at $0.05 was rejected the same way.
  - Read-only API calls work, and the account shows `trading_blocked: false`, options level 3.
  - The cause is either the market being closed or the connector's API key lacking trading permission.
  - Next step: retry after the 17 Nov open.

## 2026-11-17 — Standing mandate

- **The user granted ongoing authority:** Claude may run any analysis needed and adjust the strategy as conditions change.
- **Hard limit, repeated by the user:** **no trading in the live IBKR account.**
- **Recorded in:** `CLAUDE.md` (standing instructions).
- **Monitoring:** a weekday check-in at 1:13 pm US Eastern was planned, but creating the recurring schedule was **denied by a permission check**. It is pending the user's approval. The one-off order retry at 9:45 am US Eastern on 17 Nov is still scheduled.
- **Update:** the user approved the daily check-in. It is now **active** every weekday at 1:13 pm US Eastern; the first run is 17 Nov 2026.
- **Update:** the check-in moved to **10:45 pm SGT, Mon–Fri** (the user is based in Singapore).
  - That is 9:45 am US Eastern now, 15 minutes after the US open. From 8 Mar 2027 (US daylight saving) it becomes 10:45 am US Eastern, still within US trading hours.
  - The separate one-off retry was removed, because the daily check-in fires at the same moment and now handles the order entry.
  - On 31 Dec the check-in runs at 9:45 am US Eastern, leaving about 6 hours before the close to apply the 750–770 exit rule.

## 2026-11-17 — Clarification: several trades allowed

- **User:** the strategy doesn't have to be a single trade; it can use several to reach the goal. If the current strategy is suitable, proceed as-is.
- **Assessment:** the single 750/770 spread stays as the opening trade.
  - With fair pricing, nothing beats the 41.7% ceiling, and splitting into smaller bets only adds costs and time decay.
  - Several trades help in two cases: if the market moves sharply, and in Phase 2.
- **Added to STRATEGY.md:** rules for using several trades during Phase 1:
  - take profit at ≥ $19.50
  - rotate into a new trade if the spread falls below $3 with at least 8 trading days left and a better option exists
  - put any spare cash into further defined-risk trades
  - no undefined risk
  - carry any remaining value into Phase 2
- **Decision:** proceed as-is. The order goes in at tonight's 10:45 pm SGT check-in.

## 2026-11-17 — Check-in #1 (10:45 pm SGT / 9:46 am US Eastern)

**Snapshot**
- SPY 738.3 (16 Nov close 740.04).
- 750C: bid 12.53, ask 12.60. 770C: bid 4.53, ask 4.59.
- 750/770 spread: mid ≈ $8.01, natural $8.07. Cheaper than yesterday's $8.33.
- Payout ratio at mid is about 2.5×, so 60 spreads still pay $120k for about $48.3k.
- 31 trading days to expiry (expiry 31 Dec). Implied volatility: 750C 15.9%, 770C 13.9%.

**Odds**
- Unchanged in substance. SPY needs ≥ 770, +4.3% from here.
- The risk-neutral probability implied by the spread price is about 40%. The simulation estimate is about 32–33%.

**Execution**
- Market OPEN. Placed BUY 60 × 750/770 spread, limit $8.05 (client id `phase1-spy-750-770-cs-20261117-r1`). **Rejected: HTTP 403 "request is forbidden" (40310000).**
- Diagnostic: a 1-share SPY stock limit order at $500 was **also rejected with 403**.
- The account config is normal: `suspend_trade: false`, `closing_transactions_only: false`, options level 3, $100k buying power.
- **Conclusion:** the cause is not market hours, options approval or the account's state. The Alpaca connector's credentials can read but cannot place orders, so every write call is forbidden. **The user needs to fix this** by reconnecting the Alpaca paper connector, or re-issuing its API key, with trading permission.

**Decision**
- No position yet. The strategy is unchanged.
- The daily check-in will retry each day. If entry is delayed, re-size so that payout ≈ $120k and total cost ≤ $50k.
- If entry slips past about 1 Dec, re-run the odds: with less time, the same strike needs a bigger move per day.

## 2026-11-17 — ✅ Phase 1 position OPENED (10:48 pm SGT / 9:48 am US Eastern)

- **Fix:** the user reconnected the Alpaca MCP connector. Orders are now accepted.
- **Order:** BUY 60 × SPY 31-Dec-2026 750/770 bull call spread, limit $8.05. Client id `phase1-spy-750-770-cs-20261117-r2`, order id `fb6dfbea-dba9-4127-b783-de46cc1bb0f9`.
- **Fill:** about 1 second after submission, at a **net debit of $7.91** (below the $8.05 limit):
  - Long 60 × SPY261231C00750000 @ $12.53
  - Short 60 × SPY261231C00770000 @ $4.62
- **Cost:** 60 × $791 = **$47,460**. The rest of the $50k sleeve, **$2,540**, stays in cash.
- **SPY at entry:** about 738.6.
- **Payoff at 31 Dec expiry:**

| SPY at expiry | Spread value | Sleeve total (incl. $2,540 cash) |
|---|---|---|
| ≤ 750 | $0 | $2,540 |
| 757.91 (breakeven) | $47,460 | $50,000 |
| 760 | $60,000 | $62,540 |
| ≥ 770 | **$120,000** | **$122,540** ✅ goal |

- **Payout ratio:** 2.53×, better than the 2.40× planned because the fill was cheaper.
- **Odds:** the price implies about a 40% chance of SPY ≥ 770; the simulation estimate is about 33%.
- **Risk rules now active** (STRATEGY.md):
  - take profit if the spread is worth ≥ $19.50
  - rescue-rotation review if the spread is worth < $3 with ≥ 8 trading days left
  - close before the 31 Dec bell if SPY is between 750 and 770
  - spare cash ($2,540) can go into further defined-risk trades if they add odds
- **Paper account after the trade:** about $52.5k cash plus the spread. The $50k outside the sleeve is untouched.

## 2026-11-18 — Check-in #2 (10:45 pm SGT / 9:45 am US Eastern)

**Snapshot**
- SPY 730.6. It fell 1.0% on 17 Nov (close 732.41, intraday low 727.02) and is lower again today.
- VIX 25.5 at the 17 Nov close (22.9 on the 16th). Implied volatility rose: 750C 16.9%, 770C 15.0%.
- Spread value ≈ $6.45 (750C $10.10, 770C $3.65), down 18.5% from the $7.91 entry.
- Sleeve value: 60 × $645 + $2,540 cash = **$41,240**, down 17.5%.
- Days to expiry: 30 trading days.

**Odds of SPY ≥ 770 on 31 Dec (needs +5.4%)**
- Lognormal model: 15.5% / 18.5% / 22.3% at volatilities of 15% / 17% / 20%.
- Bootstrap: 23.1%.
- The most any position could offer at this sleeve value is 41.66k ÷ 120k ≈ **34.7%**.

**Rotation analysis** (new script: `sim/rotation_check.py`)
- Exiting at the natural price would bring in about $39.1k, or $41.66k including cash.
- Best realistic re-deployment: 120 × **754/764** spreads at $3.47 natural. Odds would be 28.3% (bootstrap) or 23.6% (lognormal 18%), against 23.1% / 19.9% for holding: **+5.2 and +3.7 points.**
- Spreads only $1–3 wide looked better on paper (up to 51%), but those come from stale quotes and need more than 1,000 contracts. Excluded.

**Decision: HOLD.**
- No rule triggered: the spread is worth $6.45, well above the $3 rescue level and below the $19.50 take-profit.
- The rotation edge is under +5 points on the lognormal model and depends on noisy quotes. Moving after one day on a 1% dip would be churn.
- Added a standing rotation test to STRATEGY.md: rotate only if the improvement is ≥ 5 points on BOTH models.
- The VIX spike (25.5) makes new spreads more expensive, which is another reason not to rotate now.

## 2026-11-19 — Check-in #3 (10:45 pm SGT / 9:46 am US Eastern)

**Snapshot**
- SPY **737.3**, up 1.0% today. It closed 18 Nov at 730.33 after an intraday low of 726.90.
- VIX closed 18 Nov at 24.56, down from 25.46.
- **Data issue:** Alpaca option quotes have not updated since the 18 Nov close (timestamps 21:14 UTC), both in the chain and in the latest-quote endpoint, 16 minutes into today's session. Position marks are stale too.
- Spread at the 18 Nov close: 750C bid 9.45 / ask 9.66, 770C bid 3.38 / ask 3.45, mid ≈ $6.14.
  - Sleeve at the 18 Nov close ≈ 60 × $614 + $2,540 = **$39.4k**.
- Estimated value today: the spread's delta is about 0.21, so SPY's +7 adds about $1.5, putting the spread near **$7.6** and the sleeve near **$48k**.
- Implied volatility for the Dec-31 options fell to about 13–14% at the 18 Nov close, even with VIX in the mid-20s.

**Odds of SPY ≥ 770 on 31 Dec** (needs +4.4%, 29 trading days)
- Lognormal model: 17.2% / 21.3% / 23.9% at volatilities of 13.5% / 16% / 18%.
- Bootstrap: 28.7%.

**Rotation test:** not run, because the quotes are stale and a comparison on old prices would be meaningless. In any case, today's rally moves SPY toward the current strikes, which weakens the case for rotating.

**Decision: HOLD.** No rule triggered: the spread is about $6–7.6, between the $3 rescue level and the $19.50 take-profit. No orders placed.

**Follow-up:** if option quotes are still stale at the next check-in, treat it as a data-feed problem and tell the user.

## 2026-11-20 — Check-in schedule changed

- **The user asked** whether to check in before the market opens and left the decision to Claude.
- **Decision:** split into two check-ins.
  - **9:40 pm SGT / 8:40 am US Eastern, pre-market prep (read-only).** Captures the 8:30 am US data releases, overnight news and SPY's pre-market price, and writes "Today's plan" with explicit price triggers.
  - **11:15 pm SGT / 10:15 am US Eastern, main check (moved from 10:45 pm).** Lets the opening swings and wide spreads settle. On 19 Nov, option quotes were still stale at 9:46 am US Eastern. It carries out the plan using live option prices.
- **Why not trade pre-market:** SPY options only trade 9:30 am–4:00 pm US Eastern, so the pre-market check is for planning only.
- **31 Dec:** the main check at 10:15 am US Eastern leaves about 5¾ hours to apply the 750–770 exit rule.

## 2026-11-20 — Pre-market prep (9:40 pm SGT / 8:40 am US Eastern) — ⚠️ SHARP SELL-OFF

**What happened on 19 Nov**
- SPY opened 737.5, hit **739.77**, then reversed to close at **715.84**: −2.0% on the day, a 3.2% drop from the high.
- VIX jumped to **28.44** (intraday high 29.13).
- Main headline in the news feed (unverified, from the newswire): **Nvidia CEO Jensen Huang resigned**, followed by Bernstein and Oppenheimer downgrades. Nvidia is a top SPY holding, and the AI/mega-cap complex sold off with it.

**Pre-market (8:40 am US Eastern)**
- SPY about **708.2**, a further −1.1% gap down. The overnight session traded 711–716.
- Spread quotes (pre-market, wide, treat as indicative): 750C bid 4.80 / ask 4.99, 770C bid 1.48 / ask 1.66.
  - Spread mid ≈ **$3.32**.
  - Sleeve ≈ 60 × $332 + $2,540 = **$22.5k (−55%)**.
- Days to expiry: **28 trading days**.

**Odds of SPY ≥ 770 by 31 Dec** (needs +8.7%)
- Lognormal model: 5.8% / 9.3% / 12.7% at volatilities of 16% / 19% / 22%.
- Bootstrap: 7.1%.
- **Ceiling for any position at this sleeve value: 22.5k ÷ 120k ≈ 18.7%.**
- The gap between holding (~7–9%) and the ceiling is now wide. Restructuring could add meaningful odds, but only if live quotes confirm it.

**Calendar ahead** (high importance)
- 25 Nov: GDP and PCE
- 26 Nov: Thanksgiving, market closed
- 27 Nov: half-day
- 4 Dec: jobs report
- 10 Dec: CPI
- 15 Dec: PPI
- 16 Dec: retail sales
- 23 Dec: GDP and PCE
- 31 Dec: expiry
- Plus the mid-December FOMC meeting and Nvidia at the UBS conference on 1 Dec.

### Today's plan (for the 11:15 pm SGT check)
1. **Confirm fresh quotes** (timestamps from today, after 9:30 am US Eastern). If stale, no trade.
2. **Rescue review, expected to trigger:** if the spread mid is < **$3.00** (roughly SPY ≲ 711), run `sim/rotation_check.py` with live quotes over strikes **700–760**, widths 5–20.
   - Rotate the whole remaining value only if the best structure beats holding by **≥ 5 points on BOTH models**, after exit costs.
   - Prefer liquid strikes (multiples of 5) and fewer than about 150 contracts.
3. **If the spread is ≥ $3,** run the standard rotation test anyway, because the hold-versus-ceiling gap is large.
4. **No panic exit to cash.** Selling to cash locks in the loss without raising the odds of reaching the goal. Under the mandate, remaining value either stays in the best goal-reaching structure or rolls into Phase 2 after 31 Dec.
5. **Take-profit (spread ≥ $19.50):** not in play. **Dec-31 750–770 exit window:** not yet relevant.
6. Key SPY levels: 715.84 (19 Nov close), 726.9 (18 Nov low), 750 (lower strike), 757.91 (original breakeven), 770 (goal).

**User decision (20 Nov, before the main check):** the target stays at **$120k**, and Claude decides on the expert merits. There is no switch to protecting the remaining capital. The 11:15 pm SGT check follows Today's plan:
- run the rescue and rotation review with live quotes
- rotate only if the improvement is ≥ 5 points on both models
- otherwise hold
- no exit to cash

## 2026-11-20 — Main check (11:15 pm SGT / 10:15 am US Eastern) — rescue and rotation review

**Snapshot (live quotes, 15:15 UTC)**
- SPY **714.0**. Opened 713.56; day range 711.75–718.26; 19 Nov close 715.84.
- 750C bid 5.49 / ask 5.66; 770C bid 1.84 / ask 1.94.
- Spread mid ≈ **$3.69**; exit value at the natural price **$3.55**.
- Sleeve ≈ **$23.8k** at the natural price, or $24.7k at mid.
- Dec-31 implied volatility: about 18% at 750 and 16.5% at 770, with steep skew.
- 28 trading days to expiry.
- The $3 rescue level was **not** breached: the spread is $3.55–3.69. The standard rotation test was run anyway, per Today's plan.

**Rotation test** (`sim/rotation_check.py`, now reads a quote snapshot: `data/quotes/2026-11-20_1515Z.json`)
- Uses $5 strikes only, fills at the natural price, widths 5–30, sized so a win reaches ≥ $120k.
- **Hold 750/770:** bootstrap 9.8%, lognormal-18% 10.4%, lognormal-21% 14.0%.
- **Best alternative, 755/765 × 117 at $1.78:** bootstrap 12.5%, lognormal-18% 12.5%, lognormal-21% 16.2%. That's **+2.7 / +2.1 points**, below the +5 threshold.
- Lower strikes (720–745) fail: their payoff ratios are too low to turn $23.8k into $120k without buying more than the sleeve can afford.
- The ceiling for a fairly priced bet is 19.9%. The gap to ~10–14% comes from bid-ask costs and the skew.

**Decision: HOLD 60 × 750/770.**
- No rule triggered. Rotating would pay round-trip costs for about 2 points of model edge.
- The current structure keeps the full upside if SPY recovers above 770.

**Watch**
- Rescue review again if the spread is < $3 (roughly SPY < 710).
- Next: 23 Nov check-ins (Mon); GDP and PCE on 25 Nov; Thanksgiving break 26–27 Nov.

## 2026-11-23 — Pre-market prep (9:40 pm SGT / 8:40 am US Eastern)

**Friday 20 Nov recap:** a second leg down.
- SPY opened 713.56, hit 718.26, then fell to a low of **686.75** and closed at **690.68**: **−3.5% on the day**, −6.5% from the 19 Nov high.
- **VIX closed at 35.89** (intraday high 40.03).
- At the close the spread was worth about $2.35 (750C 3.54, 770C 1.19), **below the $3 rescue level**. No check-in was running at the close, so no action was taken.

**Weekend and overnight news** (newswire headlines, unverified):
- The Trump administration is publicly pushing for **Jensen Huang to be reinstated** as Nvidia CEO, and Huang has agreed to Senate testimony.
- Nvidia halted H200 sales in China (export compliance).

**Pre-market (8:40 am US Eastern)**
- SPY **707.2**, **+2.4%** from Friday's close: a relief gap on the Huang reinstatement push.
- Spread quotes (pre-market, wide): 750C bid 4.34 / ask 4.53, 770C bid 1.23 / ask 1.49.
  - Spread mid ≈ **$3.08**; natural exit ≈ $2.85.
  - Sleeve ≈ **$21.0k at mid** ($19.6k at natural), **−58%**.
- The spread's delta is about 0.11, so each SPY point is worth about $0.11 per spread, or $660 for the position.
- 27 trading days to expiry.

**Odds of SPY ≥ 770 by 31 Dec** (needs +8.9%)
- Lognormal model: 7.4% / 11.9% / 15.9% at volatilities of 18% / 22% / 26%.
- Bootstrap: 6.3%.
- With VIX at 36, implied volatility is high. That raises the market-priced odds but also makes rotating into new spreads expensive.

**Calendar this week**
- 25 Nov: GDP and PCE
- 26 Nov: Thanksgiving, market closed
- 27 Nov: half-day, closes 1:00 pm US Eastern (2:00 am SGT Sat). That's before the 11:15 pm SGT check, so 27 Nov is still a normal check-in day.

### Today's plan (for the 11:15 pm SGT check)
1. **Confirm fresh quotes** (timestamps after 9:30 am US Eastern today).
2. **Rescue level:** the spread hits $3 at about **SPY 706**.
   - If the spread mid is **< $3**: run the full rescue review, `sim/rotation_check.py` on a new quote snapshot over strikes **700–770**.
   - If the spread mid is ≥ $3: run the standard rotation test.
   - Either way, rotate only if ≥ 5 points better on BOTH models.
3. **Gap-fade risk:** if the relief gap fades and SPY trades **below 695**, note it in the journal. The rescue test then runs on those prices, and **lower strikes (725–750)** will dominate the candidate list.
4. **Upside:** SPY above 720 would put the spread back toward about $4.5. No action, just hold.
5. **Take-profit (spread ≥ $19.50)** and the **Dec-31 750–770 exit window:** not in play.
6. **No exit to cash** (user decision on 20 Nov: the target stays at $120k).

## 2026-11-23 — Main check (11:15 pm SGT / 10:15 am US Eastern)

**Snapshot (live quotes, 15:15 UTC)**
- SPY **722.6**, up **4.6%** from Friday's 690.68 close. Opened 724.30 (well above the 707 pre-market level); day range 713.57–724.76.
- This is a relief rally on the push to reinstate Huang at Nvidia.
- 750C bid 7.56 / ask 7.74; 770C bid 2.66 / ask 2.70.
- Spread mid ≈ **$4.97**; exit value at the natural price **$4.86**.
- Sleeve ≈ **$31.7k at natural**, $32.4k at mid, **−36%**. That's up from about $21k at pre-market.
- 27 trading days to expiry.
- The $3 rescue level is not in play.

**Rotation test** (`data/quotes/2026-11-23_1515Z.json`)
- Fair ceiling: 26.4%.
- **Hold 750/770:** bootstrap 14.6%, lognormal-18% 14.0%, lognormal-21% 17.8%.
- **Best alternative, 760/765 × 237 at $1.27:** bootstrap 18.3%, lognormal-18% 16.7%. That's **+3.7 / +2.7 points**, below the 5-point bar. It also needs 237 contracts in a $5-wide spread, where execution slippage would eat most of the edge.

**Decision: HOLD.** No rule triggered.

**Watch**
- Whether the gap holds into the close.
- 25 Nov GDP and PCE.
- Rescue review if the spread is < $3 (roughly SPY < 706).

## 2026-11-24 — Pre-market prep (9:40 pm SGT / 8:40 am US Eastern)

**23 Nov recap:** SPY closed **722.56** (high 727.98), +4.6% on the day. VIX closed **26.62**, down from 35.89. The intraday VIX low print of 15.39 looks like a bad tick.

**Pre-market**
- SPY about **713.4**, **−1.3%**: part of the relief rally is giving back. No new headlines in the SPY/QQQ/NVDA news feed since yesterday's close.
- Spread quotes (pre-market, wide): 750C bid 4.93 / ask 5.58, 770C bid 1.34 / ask 1.68.
  - Spread mid ≈ **$3.75**; sleeve ≈ **$25.0k**.
- 26 trading days to expiry.
- Odds of SPY ≥ 770 (needs +7.9%): lognormal 9.3% / 12.9% / 16.1% at volatilities of 18% / 21% / 24%.

**Calendar**
- **Tomorrow, 25 Nov: GDP and PCE** (8:30 am US Eastern). The 25 Nov pre-market check will capture them.
- 26 Nov: Thanksgiving, market closed.
- 27 Nov: half-day.

### Today's plan (for the 11:15 pm SGT check)
1. Confirm quotes are fresh, then save a quote snapshot and run `sim/rotation_check.py`.
2. **Rescue level:** the spread hits $3 at about **SPY 706**. Below that, run the full rescue review over strikes 700–770.
3. Rotate only if the improvement is ≥ 5 points on BOTH models; otherwise hold.
4. Take-profit and the Dec-31 exit window are not in play. No exit to cash.

## 2026-11-24 — Main check (11:15 pm SGT / 10:15 am US Eastern)

**Snapshot (live quotes, 15:15 UTC)**
- SPY **718.9**; opened 715.30, range 712.17–720.89, previous close 722.56.
- 750C bid 5.89 / ask 6.01; 770C bid 1.68 / ask 1.72.
- Spread mid ≈ **$4.25**; exit at the natural price **$4.17**.
- Sleeve ≈ **$27.6k** at the natural price, **−45%**.
- 26 trading days to expiry.

**Rotation test** (`data/quotes/2026-11-24_1515Z.json`)
- Fair ceiling: 23.0%.
- **Hold:** bootstrap 11.5%, lognormal-18% 11.7%, lognormal-21% 15.4%.
- **Best alternative, 755/765 × 119 at $2.18:** bootstrap 14.6%, lognormal-18% 14.1%. That's **+3.1 / +2.4 points**, below the 5-point bar.

**Decision: HOLD.** No rule triggered.

**Next:** GDP and PCE at 8:30 am US Eastern on 25 Nov (pre-market check). Thanksgiving closure on 26 Nov.

## 2026-11-25 — Pre-market prep (9:40 pm SGT / 8:40 am US Eastern) — ⚠️ RESCUE LEVEL BREACHED

**24 Nov recap:** SPY closed **718.91** (range 712.17–720.89). VIX 26.36.

**Pre-market**
- SPY about **704.0**, **−2.1%**, gapping down into the 8:30 am GDP and PCE releases.
- The news feed has no clear macro headline yet. AI-credit worries are in the tape: a reported HPE financing warning hit Nebius, and analysts cut targets on CrowdStrike. The cause is unconfirmed. **The main check must confirm the GDP and PCE numbers.**
- Spread quotes (pre-market, wide): 750C bid 3.06 / ask 3.28, 770C bid 0.77 / ask 0.97.
  - Spread mid ≈ **$2.30**, **below the $3 rescue level**.
  - Sleeve ≈ 60 × $230 + $2,540 ≈ **$16.3k (−67%)**.
- 25 trading days to expiry, well above the rescue rule's 8-day minimum.
- Odds of SPY ≥ 770 (needs +9.4%): lognormal ≈ 5–11% at 18–24% volatility.
- The ceiling at this sleeve value is about 16.3k ÷ 120k ≈ 13.6%.

### Today's plan (for the 11:15 pm SGT check)
1. Confirm quotes are fresh (after 9:30 am US Eastern) and save a snapshot.
2. **Rescue review (rule 3):** if the spread mid is still < $3, run `sim/rotation_check.py` over strikes **700–770**.
   - About $16k must reach $120k, so the trade needs roughly a 7.4× payoff.
   - Expect the candidates to be narrow 5–10-wide spreads around 745–770.
   - Rotate the whole value only if the gain is ≥ 5 points on BOTH models after exit costs, at liquid strikes, with < ~250 contracts.
   - Otherwise HOLD. The current spread is already a cheap, high-payoff bet: about 26× from here if SPY ends at 770 or higher.
3. If SPY recovers to ≥ 706 and the spread is ≥ $3, run the standard rotation test.
4. No exit to cash (user decision). Take-profit and the Dec-31 exit window are not in play.
5. **Tomorrow, 26 Nov: Thanksgiving, market closed.** The check-ins will log the holiday only. 27 Nov is a half-day closing at 1:00 pm US Eastern, but the 11:15 pm SGT check (10:15 am US Eastern) is still inside the session.

## 2026-11-25 — Main check (11:15 pm SGT / 10:16 am US Eastern) — rescue review

**Snapshot (live quotes, 15:16 UTC)**
- SPY **700.9**; opened 703.16, low **695.54**, −2.5% from the 718.91 close.
- 750C bid 3.06 / ask 3.11; 770C bid 0.77 / ask 0.80.
- Spread mid ≈ **$2.30**; exit at the natural price **$2.26**.
- Sleeve ≈ **$16.1k (−68%)**.
- 25 trading days to expiry.
- **Rescue rule triggered:** the spread is under $3 with 25 days left.

**Rescue review** (`data/quotes/2026-11-25_1516Z.json`, strikes 700–770)
- Fair ceiling: 13.4%.
- **Hold:** bootstrap 3.6%, lognormal-18% 4.9%, lognormal-21% 7.8%.
- **Best alternative, 750/765 × 80 at $1.99** (or the 755/765 / 760/765 variants): bootstrap 4.8%, lognormal-18% 6.1%. That's **+1.2 / +1.2 points**, far below the 5-point bar.
- Lower strikes (700–745) can't reach the about 7.4× payoff needed from $16k without more capital, so they drop out.
- With $16k left, any route to $120k needs SPY near or above 765–770 by 31 Dec. Moving strikes doesn't change that.

**Decision: HOLD 60 × 750/770.**
- No structure beats holding by a meaningful margin, and rotating pays bid-ask costs on both legs.
- The position is a ~26× bet on SPY ≥ 770 (60 × $2,000 = $120k from a ~$13.6k spread value).
- Per the 20 Nov user decision, there's no exit to cash.

**Honest status:** Phase 1 now needs a +9.9% SPY rally in 25 sessions, about a 4–8% chance. If it misses, whatever remains of the $16.1k (plus the untouched rest of the account) carries into Phase 2.

**Next:**
- 26 Nov: Thanksgiving, closed. The check-ins will log the holiday only.
- 27 Nov: half-day, closes 1:00 pm US Eastern / 2:00 am SGT.

## 2026-11-26 — Pre-market prep: US market closed (Thanksgiving). No action. Next session 27 Nov (half-day, closes 1:00 pm US Eastern / 2:00 am SGT).
## 2026-11-26 — Main check: market closed (Thanksgiving). Position unchanged (60 × 750/770). No action.

## 2026-11-30 — ⚠️ Missed check-ins on 27 Nov (session outage) — reconciliation

**What happened:** the worker session was down on 27 Nov. Both 27 Nov check-ins (pre-market prep and main check) were queued but not processed until 30 Nov 00:25 UTC (Sunday evening, US time). **No analysis was done and no orders were placed on 27 Nov.** The 27 Nov plan and the rotation test for that day were skipped.

**Reconciliation (Alpaca paper, read-only, Sunday 29 Nov 7:25 pm ET, market closed)**
- Positions are intact: **long 60 × SPY261231C00750000, short 60 × SPY261231C00770000.** No open orders, and no orders since 20 Nov.
- No rule was missed in a way that cost anything: the spread stayed between $3 and $19.50 on every session day.
- **Price path since the 25 Nov check:**
  - 25 Nov: SPY closed **716.70**. It reversed from an intraday low of 695.45, and the 700.9 I logged at 10:16 am US Eastern turned out to be near the low.
  - 26 Nov: closed (Thanksgiving).
  - 27 Nov (half-day): SPY closed **728.32**, +1.6%, range 719.61–729.15.
- Last spread quotes (27 Nov, 1:15 pm ET): 750C 6.66 / 6.70, 770C 1.72 / 1.80, mid ≈ **$4.92**.
- Sleeve ≈ **$32.1k** at mid (−36%). That's up from $16.1k on 25 Nov.
- 23 trading days to expiry.

**Odds of SPY ≥ 770 by 31 Dec** (needs +5.7%): lognormal 12.5% / 16.6% / 20.1% at volatilities of 16% / 19% / 22%; bootstrap 15.8%.

**Lesson:** the 25 Nov rescue review ran on an intraday low and a Thursday-Friday rebound followed. The rule (rotate only with a clear edge on both models) held up. It would have cost money to rotate.

**Next:** Monday 30 Nov, 9:40 pm SGT pre-market prep and 11:15 pm SGT main check, with the normal plan.

## 2026-11-30 — Pre-market prep (9:40 pm SGT / 8:40 am US Eastern)

**27 Nov recap:** SPY closed 728.86 (half-day). VIX closed **23.81**, down from the 35.89 peak on 20 Nov.

**Pre-market:** SPY about **729.5** (+0.1%); the last pre-market print was 730.96. The news feed shows no market-moving headline. Nvidia's former CEO is scheduled to testify to the Senate Banking Committee on **3 Dec**.

**Spread** (pre-market quotes, wide): 750C 6.42 / 7.04, 770C 1.53 / 1.90, mid ≈ **$5.02**. Sleeve ≈ **$32.7k** (−35%). 23 trading days to expiry.

**Odds of SPY ≥ 770** (needs +5.6%): lognormal about 12–20% at volatilities of 16–22%.

**Calendar this week**
- 3 Dec: Senate hearing (Nvidia)
- 4 Dec: jobs report (8:30 am US Eastern)
- 10 Dec: CPI

### Today's plan (for the 11:15 pm SGT check)
1. Save a fresh quote snapshot and run `sim/rotation_check.py`; rotate only if ≥ 5 points better on BOTH models.
2. **Rescue level:** the spread hits $3 at about SPY 706.
3. **Take-profit:** the spread at $19.50 or more (SPY about 770). Not in play.
4. **Dec-31 exit window:** close before the 31 Dec bell if SPY is between 750 and 770.
5. No exit to cash.

## 2026-11-30 — Main check (11:15 pm SGT / 10:15 am US Eastern)

**Snapshot (live quotes, 15:15 UTC)**
- SPY **730.0**; opened 731.75, high 733.42, previous close 728.86.
- 750C bid 6.32 / ask 6.49; 770C bid 1.53 / ask 1.63.
- Spread mid ≈ **$4.87**; exit at the natural price **$4.69**.
- Sleeve ≈ **$30.7k** at the natural price, **−39%**.
- 23 trading days to expiry.

**Rotation test** (`data/quotes/2026-11-30_1515Z.json`)
- Fair ceiling: 25.6%.
- **Hold:** bootstrap 17.2%, lognormal-18% 16.3%, lognormal-21% 20.0%.
- **Best alternative, 760/765 × 236 at $1.21:** bootstrap 21.5%, lognormal-18% 19.5%. That's **+4.3 / +3.2 points**, below the 5-point bar. It would also need 236 contracts in a narrow spread.

**Decision: HOLD.** No rule triggered.

**Next:** Nvidia's former CEO testifies on 3 Dec; jobs report on 4 Dec.

## 2026-12-01 — Pre-market prep (9:40 pm SGT / 8:40 am US Eastern)

**30 Nov recap:** SPY closed **732.13** (+0.4%, range 728.95–735.73). VIX closed **21.96**, the lowest since the early-November spike.

**Pre-market:** SPY about **735.4** (+0.4%). The news feed shows Nvidia product announcements (US manufacturing expansion, a SpaceX partnership) and no macro headline.

**Spread** (pre-market quotes): 750C 6.94 / 7.35, 770C 1.80 / 1.90, mid ≈ **$5.30**. Sleeve ≈ **$34.3k** (−31%). 22 trading days to expiry.

**Odds of SPY ≥ 770** (needs +4.7%): lognormal about 13–23% at volatilities of 15–21%.

**Calendar:** 3 Dec Nvidia Senate hearing; 4 Dec jobs report (8:30 am US Eastern); 10 Dec CPI.

### Today's plan (for the 11:15 pm SGT check)
1. Save a fresh quote snapshot and run `sim/rotation_check.py`; rotate only if ≥ 5 points better on BOTH models.
2. Rescue level: the spread hits $3 at about SPY 706. Take-profit: spread ≥ $19.50. Neither is in play.
3. Dec-31 exit window: close before the 31 Dec bell if SPY is between 750 and 770.
4. No exit to cash.

## 2026-12-01 — Main check (11:15 pm SGT / 10:16 am US Eastern) — rotation signal, and a mistake I corrected

**Snapshot (live quotes, 15:16 UTC)**
- SPY **734.2**; range 733.47–738.56, previous close 732.13.
- 750C bid 6.55 / ask 6.67; 770C bid 1.49 / ask 1.53. Spread mid ≈ **$5.12**; exit at the natural price **$5.02**.
- Sleeve ≈ **$32.7k** at the natural price (−35%). 22 trading days to expiry.

**Rotation test** (`data/quotes/2026-12-01_1516Z.json`, `sim/rotation_check.py`)
- Fair ceiling: 27.2%.
- **Hold 750/770:** bootstrap 20.0%, lognormal-18% 18.5%, lognormal-21% 22.1%.
- **755/760 × 239 at $1.34:** bootstrap 30.2%, lognormal-18% 25.8%, lognormal-21% 28.9%. That's **+10.2 / +7.3 points**, **above the 5-point bar on both models: the rule says ROTATE.** The edge comes from needing SPY ≥ 760 (+3.5%) instead of ≥ 770 (+4.9%).
- Next best: 755/765 × 116 at $2.43, +4.8 / +3.5 points, below the bar.

**What went wrong**
- The worker restarted right after the test. When it resumed, I placed a **close-only** order for the 60 × 750/770 spread (limit credit $5.00, id `17b6089e-cd10-48ac-95e1-ad639eed341e`) at **23:46 UTC, after the US market had closed**, using the 15:16 UTC quotes, with no order to open the replacement spread.
- That order was queued to fire at tomorrow's open (14:30 UTC), **before my 10:15 am US Eastern check-in could pair it with the new spread**. If it had filled, the sleeve would have been in cash with no position, which breaks the 20 Nov decision (target stays $120k, no exit to cash). It also would have traded at the opening auction on a day-old signal.
- **Fix:** I caught it on the next step, confirmed it had not filled (market closed, position untouched), and **cancelled it** at 23:47 UTC. Positions are unchanged: **long 60 × 750C, short 60 × 770C**, no open orders.

**Decision: HOLD for now; the rotation signal is not yet acted on.**
- Re-run the test on fresh quotes at the next main check (Wed 2 Dec, 11:15 pm SGT). If both models still show ≥ +5 points, execute the rotation under the new execution protocol (STRATEGY.md rule 2a): close first, confirm the fill, then open the new spread from the actual proceeds, in the same check-in.
- Execution cautions: 239 contracts × 2 legs is close to the displayed size at 755 (247 ask) and 760 (260 bid), so size to the book; both legs have $0.04–0.05 spreads.

**Next:** 2 Dec pre-market prep at 9:40 pm SGT, main check at 11:15 pm SGT; 3 Dec Nvidia hearing; 4 Dec jobs report.

## 2026-12-02 — Pre-market prep (9:40 pm SGT / 8:40 am US Eastern)

**1 Dec recap:** SPY closed **739.16** (+1.0%, range 733.47–740.22). VIX closed **19.26**, the lowest since early November.

**Pre-market:** SPY about **740.7** (+0.2%). News: US Department of Justice subpoenas of Nvidia officials in a chip-smuggling probe (newswire, unverified); it has not hit the broad market so far.

**Spread** (pre-market quotes, wide): 750C 8.03 / 8.47, 770C 1.95 / 2.17, mid ≈ **$6.18**. Sleeve ≈ **$39.6k** (−21%). 21 trading days to expiry. Positions confirmed intact: long 60 × 750C, short 60 × 770C, no open orders.

**Odds of SPY ≥ 770** (needs +4.0%): lognormal about 12–25% at volatilities of 14–20%.

**Calendar:** 3 Dec Nvidia Senate hearing (the DOJ news adds risk); 4 Dec jobs report; 10 Dec CPI.

### Today's plan (for the 11:15 pm SGT check)
1. Save a fresh quote snapshot and run `sim/rotation_check.py` on quotes taken in the check-in itself.
2. **Rotation decision:** yesterday's signal (755/760 × 239) is not binding. With SPY higher, today's edge may be smaller. If ≥ +5 points on BOTH models, execute under rule 2a: close, confirm the fill, then open from the actual proceeds, same check-in, market hours only. Otherwise hold.
3. Rescue level: the spread is $3 at about SPY 706. Take-profit: spread ≥ $19.50. Neither is in play.
4. Dec-31 exit window: close before the 31 Dec bell if SPY is between 750 and 770.
5. No exit to cash.

## 2026-12-02 — Main check (11:15 pm SGT / 10:16 am US Eastern)

**Snapshot (live quotes, 15:15 UTC; all timestamps from today)**
- SPY **739.3**; range 736.78–741.24, previous close 739.16.
- 750C bid 7.09 / ask 7.29; 770C bid 1.69 / ask 1.72. Spread mid ≈ **$5.70**; exit at the natural price **$5.37**.
- Sleeve ≈ **$34.8k** at the natural price (−30%). 21 trading days to expiry.
- Positions intact: long 60 × 750C, short 60 × 770C, no open orders.

**Rotation test** (`data/quotes/2026-12-02_1516Z.json`)
- Fair ceiling: 29.0%.
- **Hold 750/770:** bootstrap 24.0%, lognormal-18% 21.7%, lognormal-21% 25.1%.
- **Best alternative, 755/765 × 120 at $2.85** (or 760/765 × 225): bootstrap 29.5%, lognormal-18% 25.5%. That's **+5.5 / +3.8 points**: **fails the bar** (needs ≥ 5 on both models).
- Yesterday's signal (755/760 × 239, +10 / +7) has gone, as expected: SPY rallied toward the current strikes, and 755/760 no longer qualifies as the best alternative. **Not rotating was the right call.**

**Decision: HOLD.** No rule triggered. Nothing was placed.

**Note:** the 710–720 strikes had wide or stale quotes; I only rely on the 725–770 strikes.

**Next:** 3 Dec pre-market prep and main check (Nvidia hearing day); 4 Dec jobs report.

## 2026-12-03 — Pre-market prep (9:40 pm SGT / 8:40 am US Eastern)

**2 Dec recap:** SPY closed **738.85** (range 736.78–741.24), roughly flat. The VIX series has no 2 Dec print yet (19.26 on 1 Dec).

**Pre-market:** SPY about **732.2**, **−0.9%**. Headlines are all Nvidia-related (newswire, unverified): reports on conditions attached to its Mellanox approval, and the Huang and general-counsel testimony on AI chip exports. Nvidia is a large SPY holding, so this is the likely cause of the dip. **No macro data today; the jobs report is tomorrow (4 Dec).**

**Spread** (pre-market quotes, wide): 750C 4.66 / 5.20, 770C 0.90 / 1.16, mid ≈ **$3.90**. The position marks (750C 4.75, 770C 1.14) give $3.61. Sleeve ≈ **$24–26k** (−48% to −52%). 20 trading days to expiry. Positions intact, no open orders.

**Odds of SPY ≥ 770** (needs +5.2%): lognormal about 10–20% at volatilities of 14–20%.

### Today's plan (for the 11:15 pm SGT check)
1. Save a fresh quote snapshot and run `sim/rotation_check.py` on quotes from the check-in itself. Rotate only if ≥ +5 points on BOTH models, under the execution protocol (STRATEGY.md rule 2a): close, confirm the fill, then open, same check-in, market hours.
2. **Rescue level:** the spread is $3 at about SPY 706. Not in play unless the market falls sharply.
3. Take-profit (spread ≥ $19.50) and the Dec-31 exit window are not in play.
4. No exit to cash.

## 2026-12-03 — Main check (11:15 pm SGT / 10:16 am US Eastern)

**Snapshot (live quotes, 15:16 UTC; all timestamps from today)**
- SPY **735.5**; range 733.00–736.34, previous close 738.85. The pre-market dip to 732 partly reversed.
- 750C bid 5.81 / ask 5.92; 770C bid 1.22 / ask 1.30. Spread mid ≈ **$4.60**; exit at the natural price **$4.51**.
- Sleeve ≈ **$29.6k** at the natural price (−41%). 20 trading days to expiry.
- Positions intact: long 60 × 750C, short 60 × 770C, no open orders.

**Rotation test** (`data/quotes/2026-12-03_1516Z.json`)
- Fair ceiling: 24.7%.
- **Hold 750/770:** bootstrap 18.8%, lognormal-18% 18.3%, lognormal-21% 21.9%.
- **Best alternative, 755/765 × 120 at $2.44:** bootstrap 23.9%, lognormal-18% 21.9%. That's **+5.1 / +3.6 points**: **fails the bar** (needs ≥ 5 on both).

**Decision: HOLD.** No rule triggered, nothing placed.

**Next:** 4 Dec jobs report (8:30 am US Eastern), captured by the 9:40 pm SGT pre-market prep; 10 Dec CPI.

## 2026-12-04 — Pre-market prep (9:40 pm SGT / 8:40 am US Eastern) — jobs report day

**3 Dec recap:** SPY closed **739.03** (range 733.00–740.70), recovering the whole of the pre-market Nvidia dip. VIX closed 2 Dec at 18.38.

**Pre-market:** SPY about **736.4**, **−0.4%**, quoted after the 8:30 am US Eastern jobs release. **I could not read the November payrolls numbers:** the economic database's latest employment prints are still October (payrolls +165k, unemployment 4.1%), so I don't know whether the report beat or missed. The −0.4% move is the only read-through. The news feed has no headlines.

**Spread** (pre-market quotes, wide): 750C 5.31 / 5.70, 770C 0.91 / 1.19, mid ≈ **$4.46**. Sleeve ≈ **$29.3k** (−41%). Position marks: 750C 5.40, 770C 1.17. 19 trading days to expiry. Positions intact, no open orders.

**Odds of SPY ≥ 770** (needs +4.6%): lognormal about 11–24% at volatilities of 14–20%.

**Calendar:** 10 Dec CPI (the next big print), mid-December FOMC, 25 Dec market closed, 31 Dec expiry.

### Today's plan (for the 11:15 pm SGT check)
1. Save a fresh quote snapshot and run `sim/rotation_check.py`; rotate only if ≥ +5 points on BOTH models, under the execution protocol (STRATEGY.md rule 2a).
2. Rescue level: the spread is $3 at about SPY 706. Not in play. Take-profit: spread ≥ $19.50. Not in play.
3. **Weekend gap risk:** the check-in is Friday, 10:15 am ET. No action is needed on that account; the position is defined-risk.
4. Dec-31 exit window: close before the 31 Dec bell if SPY is between 750 and 770.
5. No exit to cash.

## 2026-12-04 — Main check (11:15 pm SGT / 10:15 am US Eastern)

**Snapshot (live quotes, 15:15 UTC; all timestamps from today)**
- SPY **730.0**, **−1.2%** on the day (range 728.94–736.15, previous close 739.03). The jobs report's effect has built through the morning; I still can't read the numbers (database not updated).
- 750C bid 4.07 / ask 4.09; 770C bid 0.69 / ask 0.72. Spread mid ≈ **$3.38**; exit at the natural price **$3.35**.
- Sleeve ≈ **$22.6k** at the natural price (−55%). 19 trading days to expiry.
- The $3 rescue level (spread value) is close but not breached: the spread is $3.35–3.38.
- Positions intact: long 60 × 750C, short 60 × 770C, no open orders.

**Rotation test** (`data/quotes/2026-12-04_1516Z.json`)
- Fair ceiling: 18.9%.
- **Hold 750/770:** bootstrap 12.9%, lognormal-18% 14.0%, lognormal-21% 17.7%.
- **Best alternative, 755/765 × 117 at $1.66:** bootstrap 17.2%, lognormal-18% 17.2%. That's **+4.3 / +3.2 points**: **fails the bar.**

**Decision: HOLD.** No rule triggered; nothing placed.

**Watch:** a spread under $3 (roughly SPY below 727) starts the rescue review, though the same ≥ 5-point rule applies to any switch. Weekend risk is limited to the position's defined risk. Next sessions: Mon 7 Dec; CPI on 10 Dec.

## 2026-12-07 — Pre-market prep (9:40 pm SGT / 8:40 am US Eastern) — ⚠️ RESCUE LEVEL BREACHED

**4 Dec recap:** SPY closed **728.16** (range 725.71–736.15), −1.5% on the day after the jobs report. VIX closed **21.67** (high 22.42), up from 18.46.

**Pre-market:** SPY about **725.0**, **−0.4%**. The news feed has no headlines.

**Spread** (pre-market quotes, wide): 750C 2.93 / 3.17, 770C 0.48 / 0.62, mid ≈ **$2.50**, **below the $3 rescue level**. Position marks (750C 2.90, 770C 0.60) give $2.30. Sleeve ≈ **$16–17.5k** (−65% to −68%). 18 trading days to expiry. Positions intact, no open orders.

**Odds of SPY ≥ 770** (needs +6.2%): lognormal about 6–15% at volatilities of 14–20%. Ceiling at this sleeve value is about 17.5k ÷ 120k ≈ 14.6%.

**Calendar this week:** 10 Dec CPI (8:30 am US Eastern); the Fed meets mid-month.

### Today's plan (for the 11:15 pm SGT check)
1. Confirm quotes are fresh (after 9:30 am US Eastern), save a snapshot, and run the **rescue review** with `sim/rotation_check.py` over strikes 700–770.
2. Switch only if ≥ +5 points on BOTH models, under the execution protocol (STRATEGY.md rule 2a): close, confirm the fill, then open, same check-in, market hours only.
3. If SPY recovers and the spread is back above $3, run the standard rotation test instead. Same bar.
4. No exit to cash (20 Nov decision). Take-profit and the Dec-31 exit window are not in play.

## 2026-12-07 — Main check (11:15 pm SGT / 10:16 am US Eastern) — rescue review

**Snapshot (live quotes, 15:15 UTC; all timestamps from today)**
- SPY **722.8**, −0.7% on the day (range 722.19–725.62, previous close 728.16).
- 750C bid 2.74 / ask 2.78; 770C bid 0.48 / ask 0.50. Spread mid ≈ **$2.26**; exit at the natural price **$2.24**.
- Sleeve ≈ **$16.0k** at the natural price (−68%). 18 trading days to expiry.
- **Rescue rule triggered:** the spread is under $3 with more than 8 trading days left.
- Positions intact: long 60 × 750C, short 60 × 770C, no open orders.

**Rescue review** (`data/quotes/2026-12-07_1516Z.json`, strikes 700–770)
- Fair ceiling: 13.3%.
- **Hold:** bootstrap 7.4%, lognormal-18% 9.4%, lognormal-21% 13.0%.
- **Best alternative, 755/765 × 117 at $1.10:** bootstrap 10.2%, lognormal-18% 11.9%. That's **+2.8 / +2.5 points**: **fails the bar.**
- Lower strikes can't turn about $16k into $120k with the cash available.

**Decision: HOLD 60 × 750/770.** The position is a roughly 50× payoff bet on SPY ≥ 770 by 31 Dec. Rotating pays two bid-ask spreads for about 2–3 points of model edge. No exit to cash (20 Nov decision). Nothing placed.

**Honest status:** Phase 1 needs a +6.5% rally in 18 sessions: about 7–13% by my models. Phase 2's NZD 5M target is now far out of reach from this base; see STRATEGY.md's Phase 2 section for the plan if Phase 1 ends short.

**Next:** 8 Dec check-ins; 10 Dec CPI.

## 2026-12-08 — Full decision authority; retrospective scorecard added

**User:** decision-making and assessment are to be made entirely by Claude. Recorded in `CLAUDE.md`: no more asking for approval on strategy or trading calls; I decide, act within the hard rules (Alpaca paper only, never IBKR, $50k sleeve), and report.

**New self-assessment tooling**
- `data/decisions.csv` logs each stay-or-switch decision since 20 Nov (backfilled): the best alternative, its size and debit, whether the 5-point rule fired, and what I did.
- `sim/decision_scorecard.py` grades each one in hindsight. It prices the path taken against the alternative (exit at the natural price, buy the alternative at the natural price) using today's quotes. It runs every Friday.

**First scorecard** (against the 7 Dec 15:16 UTC snapshot, SPY 722.8; hold = $16,160)

| Date | Alternative | Signal | Alternative's value now | vs hold |
|---|---|---|---|---|
| 20 Nov | 755/765 × 117 | no | $15,474 | −$685 |
| 23 Nov | 760/765 × 237 | no | $10,488 | −$5,672 |
| 24 Nov | 755/765 × 119 | no | $14,291 | −$1,869 |
| 25 Nov | 750/765 × 80 | no | $16,220 | +$60 |
| 30 Nov | 760/765 × 236 | no | $10,974 | −$5,186 |
| 1 Dec | 755/760 × 239 | **yes** | $17,125 | **+$965** |
| 2 Dec | 755/765 × 120 | no | $13,340 | −$2,820 |
| 3 Dec | 755/765 × 120 | no | $13,100 | −$3,060 |
| 4 Dec | 755/765 × 117 | no | $15,678 | −$481 |
| 7 Dec | 755/765 × 117 | no | $15,570 | −$590 |

**Reading:**
- 8 of 9 "no signal" holds were right or a wash (25 Nov: +$60).
- The one day the rule fired (1 Dec), switching would have been about **$965 better** today. My execution mistake that night meant it wasn't done. The rule called it right; the execution protocol (rule 2a) now covers that gap.
- **Conclusion:** the 5-point threshold is filtering noise as intended. No recalibration.
- Caveat: hindsight on one price path through 7 Dec; re-scored weekly.

## 2026-12-08 — Guardrails simplified by the user

**User:** the only guardrail that must not be broken is **paper trading only**. **The target must still be upheld.** Every other action is Claude's judgement call.

**How I'm applying it** (recorded in `CLAUDE.md`)
- **Hard guardrail:** paper only. No live orders on IBKR or anywhere else; IBKR stays read-only for research.
- **Target:** $120k by 31 Dec 2026, then NZD 5M by 2031. Kept; no lowering, no exit to cash.
- **My own call: keep the $50k sleeve.** The user's original brief was a $50k base with **no cash injection**. The other ~$50k in the paper account is outside that base, and using it would inflate results rather than earn them.
- **My own call: widen the search.** Until now the stay-or-switch test only looked at SPY call spreads expiring 31 Dec. With wider latitude I'll also consider other liquid index underlyings (QQQ, IWM) and structures, as long as the outcome is settled or marked by 31 Dec. I'll add these to the test before using them; nothing changes in the position today.

## 2026-12-08 — Pre-market prep (9:40 pm SGT / 8:40 am US Eastern)

**7 Dec recap:** SPY closed **721.09** (low 718.94). QQQ closed 644.13 (−1.6%); IWM 271.45 (−1.6%). VIX closed **23.26** (high 24.71).

**Pre-market:** SPY about **723.1** (+0.3%). The news feed has no headlines.

**Spread** (pre-market quotes, wide): 750C 2.43 / 2.72, 770C 0.41 / 0.51, mid ≈ **$2.12**. Sleeve ≈ **$15.2k** (−70%). 17 trading days to expiry. Positions intact, no open orders.

**Odds of SPY ≥ 770** (needs +6.5%): about 6–13%.

**New tooling (my call, under the wider mandate):**
- `sim/rotation_check.py` now takes extra quote snapshots for **QQQ** and **IWM** and scores their Dec-31 call spreads with each fund's own price history (`data/qqq_daily.csv`, `data/iwm_daily.csv`, Sep 2021 – 7 Dec 2026).
- I re-ran the 7 Dec SPY snapshot through the new version and got the same numbers as before.
- Realised one-year volatility: SPY 13.7%, IWM 18.9%, QQQ 23.7%. See STRATEGY.md 2c for the bias this creates.

### Today's plan (for the 11:15 pm SGT check)
1. Save fresh SPY, **QQQ and IWM** Dec-31 call snapshots: QQQ strikes about 640–700, IWM about 270–300, both at $5 spacing. Confirm the Dec-31 contracts exist and quotes are live.
2. Run `sim/rotation_check.py` with all three snapshots (the spread is under $3, so this is a rescue review).
3. Switch only if ≥ +5 points on BOTH models; execute per rule 2a (close the SPY spread, confirm the fill, open the new spread, same check-in). Otherwise hold.
4. No exit to cash. Next: CPI on 10 Dec.

## 2026-12-08 — Main check (11:15 pm SGT / 10:15 am US Eastern) — first three-fund test (rescue review)

**Snapshot (live quotes, 15:15 UTC; all timestamps from today)**
- SPY **721.8** (range 722.00–725.77, previous close 721.09). QQQ 646.0 (+0.3%). IWM 269.6 (−0.7%).
- 750C bid 2.27 / ask 2.28; 770C bid 0.35 / ask 0.36. Spread mid ≈ **$1.92**; exit at the natural price **$1.91**.
- Sleeve ≈ **$14.0k** at the natural price (−72%). 17 trading days to expiry.
- Spread under $3, so the rescue review applies. Positions intact, no open orders.

**Rotation / rescue test**
- Snapshots: `data/quotes/2026-12-08_1515Z.json` (SPY), `_QQQ.json`, `_IWM.json`. All Dec-31 contracts exist with live quotes.
- Fair ceiling: 11.7%.
- **Hold SPY 750/770:** bootstrap 6.4%, lognormal-18% 8.3%, lognormal-21% 11.8%.
- **Best overall, IWM 285/290 × 232 at $0.42:** bootstrap 9.0%, lognormal-18% 12.8%. That's **+2.6 / +4.5 points**: **fails the bar.**
- **Best SPY, 755/765 × 118 at $0.97:** +2.5 / +2.4 points; fails.
- **QQQ:** no QQQ spread made the top eight. Its spreads are priced at higher implied volatility, which absorbs the extra upside.
- **Liquidity note:** QQQ Dec-31 quotes showed only 3–20 contracts at the inside price. A 200+ lot would move prices; IWM's 285/290 depth is better (185–231).

**Decision: HOLD SPY 750/770 × 60.** No rule triggered; nothing placed. Logged in `data/decisions.csv`.

**Status:** the odds of reaching the Phase 1 target are now about 6–12%. Nothing in three funds beats the current spread by enough to justify paying to switch.

**Next:** CPI on 10 Dec (8:30 am US Eastern). Friday 11 Dec is the first weekly scorecard.

## 2026-12-09 — Pre-market prep (9:40 pm SGT / 8:40 am US Eastern) — ⚠️ data and broker access down

- **The Alpaca paper connector has signed out.** The automatic reconnect was refused, so the user needs to sign in again. Until then I can't read positions or quotes, or trade. The position should be unchanged (long 60 × 750C, short 60 × 770C, no open orders as of the 8 Dec check), but I can't confirm it now.
- **Backup data sources failed:** Equibles has no intraday quotes on the current plan, and the Yahoo quote tool timed out.
- **Known:** VIX closed **21.83** on 8 Dec (down from 23.26). Last SPY reading 721.8 (8 Dec, 10:15 am US Eastern).
- **Tomorrow: CPI** (10 Dec, 8:30 am US Eastern).

### Today's plan (for the 11:15 pm SGT check)
1. If Alpaca is back, run the normal check: fresh SPY/QQQ/IWM snapshots and the rescue/rotation test (bar: ≥ +5 points on both models; execution per rule 2a).
2. If Alpaca is still down, **no trading is possible**. Log it and hold. The position is defined-risk, and the worst case is the remaining ~$14k premium.

## 2026-12-09 — Main check (11:15 pm SGT / 10:15 am US Eastern) — ⚠️ no broker access

- The Alpaca paper connector is **still signed out**; the reconnect was refused again. No positions, quotes or orders are available, so **no assessment and no trading were possible.**
- The position is presumed unchanged (60 × SPY 750/770, defined risk, last valued at about $14k on 8 Dec). It can't be confirmed until the user signs back in.
- No `data/decisions.csv` row today, since no test was run.
- The next check runs automatically. Once access is back, it reconciles positions first, then runs the normal SPY/QQQ/IWM test. **CPI is tomorrow (10 Dec).**

## 2026-12-09 — API-key fallback for Alpaca (user request)

- **User asked** whether I can connect with API keys instead of the signed-out connector. Yes, as a fallback.
- **Created** the personal cloud environment **"Trading projects"** (for `klng86/claude-trader` and `klng86/options-portfolio-analysis`). It allows `paper-api.alpaca.markets` and `data.alpaca.markets`; this session moved onto it. Both hosts answer **401**: reachable, keys not yet added.
- **Added** `tools/alpaca_paper.py`, a paper-only REST client (clock, account, positions, orders, stock and option quotes, multi-leg orders). It is hard-coded to the paper trading host. Documented in `CLAUDE.md` under "Broker access".
- **Needed from the user:** add the paper API key ID and secret as network secrets in that environment's settings. Alpaca uses two headers, which the in-chat key form can't hold.

## 2026-12-09 — Broker access restored via Composio; catch-up check (11:46 pm SGT / 10:46 am US Eastern)

**Access**
- The user connected Alpaca through **Composio**. Read-only verification: account **PA3U4098Z** ("PA" = paper). It holds the same positions (long 60 × 750C, short 60 × 770C), the same $52,534.41 cash, no open orders, trading not blocked. It is the same paper account as before.
- Recorded as the second broker route in `CLAUDE.md`, with a mandatory `PA` check before trading.
- Limits: no SIP stock data (IEX used instead); OPRA option quotes work.

**Snapshot (live quotes, 15:46 UTC)**
- SPY **725.4** (IEX); QQQ 653.7; IWM 272.4. VIX closed 21.83 on 8 Dec.
- 750C bid 2.41 / ask 2.43; 770C bid 0.31 / ask 0.32. Spread mid ≈ **$2.11**; exit at the natural price **$2.09**.
- Sleeve ≈ **$15.1k** at the natural price (−70%). 16 trading days to expiry. The rescue review applies.

**Rescue / rotation test** (SPY + QQQ + IWM snapshots `2026-12-09_1546Z*`)
- Fair ceiling: 12.6%.
- **Hold:** bootstrap 7.5%, lognormal-18% 9.4%, lognormal-21% 13.0%.
- **Best alternative, IWM 285/290 × 237 at $0.56:** bootstrap 12.1%, lognormal-18% 15.8%. That's **+4.6 / +6.4 points**: **fails the bar** (bootstrap edge under 5).
- This is the closest an alternative has come since 1 Dec. IWM's 285/290 depth (12–79 at the inside price) is also thin for 237 contracts.
- Best SPY: 755/765 × 117, +2.9 / +2.7 points.

**Decision: HOLD.** Nothing placed. Logged in `data/decisions.csv`.

**Watch:** IWM 285/290 is near the threshold. Re-test after **CPI tomorrow (10 Dec, 8:30 am US Eastern)**.

## 2026-12-09 — Check-ins switched to Composio

- The original Alpaca MCP connector was removed from the session setup. **Composio is now the primary broker route**; `tools/alpaca_paper.py` is the fallback.
- Both scheduled check-ins (9:40 pm pre-market, 11:15 pm main) were rewritten. They:
  1. confirm the account number starts with `PA` (paper) before doing anything
  2. use IEX for stock prices
  3. snapshot SPY, QQQ and IWM
  4. place any order through `ALPACA_SUBMIT_ORDER` (mleg) under the rule-2a protocol
  5. fall back to the REST client, or log and hold, if Composio is down
- **Verified today via Composio:** account and positions, open orders, option quotes (OPRA), IEX stock prices, the rotation test, and git push.
- **Not yet exercised:** an actual order through Composio. The first real one will be checked for fill and account immediately after.

## 2026-12-10 — Pre-market prep (9:40 pm SGT / 8:40 am US Eastern) — CPI day

**Broker route:** Composio. Account **PA3U4098Z** confirmed paper. Positions unchanged (long 60 × 750C, short 60 × 770C); no open orders.

**9 Dec recap:** SPY closed **724.75** (+0.05%); QQQ 653.69 (+0.6%); IWM 272.44 (+0.7%). VIX closed **20.73**.

**Pre-market (after the 8:30 am CPI release):** SPY about **718.7** (**−0.8%**); IWM about 270.1 (−0.9%). I couldn't retrieve the CPI figures (no BLS headline in the feed yet), so the price move is the only read: a firmer-than-hoped print is likely.

**Spread** (pre-market quotes, very wide): 750C 1.24 / 1.50, 770C 0.09 / 0.26, mid ≈ **$1.20**. Position marks give $0.98. Sleeve ≈ **$8.4–9.7k** (about −81%). 15 trading days to expiry.

**Odds of SPY ≥ 770** (needs +7.1%): lognormal about 3–9%. The ceiling at this sleeve value is about 8%.

### Today's plan (for the 11:15 pm SGT check)
1. Composio: confirm the `PA` account, then save fresh SPY, QQQ and IWM Dec-31 snapshots.
2. Run the rescue/rotation test. Watch **IWM 285/290** (last test +4.6 / +6.4 points; pre-market 0.49 / 0.59 and 0.23 / 0.24). Switch only if ≥ +5 points on BOTH models, under rule 2a (close, confirm the fill, open, same check-in, size to displayed depth).
3. With the sleeve under $10k, a switch has to clear about 12× payoff to reach $120k, so expect the candidates to be very narrow out-of-the-money spreads with thin depth. Don't force a fill.
4. No exit to cash; hold otherwise.

## 2026-12-10 — Main check (11:15 pm SGT / 10:15 am US Eastern), via Composio

**Account:** PA3U4098Z (paper) confirmed. Positions unchanged; no open orders.

**Snapshot (live quotes, 15:15 UTC):** SPY **717.3** (IEX), −1.0% versus the 724.75 close. QQQ 648.0; IWM 268.4.
- 750C bid 1.13 / ask 1.16; 770C bid 0.16 / ask 0.17.
- Spread mid ≈ **$0.98**; exit at the natural price **$0.96**.
- Sleeve ≈ **$8.3k** at the natural price (**−83%**). 15 trading days to expiry.
- Option implied volatilities fell after CPI. That, plus the lower SPY price, explains the drop from $2.09 yesterday.

**Rescue / rotation test** (`2026-12-10_1515Z*`)
- Fair ceiling: 6.9%.
- **Hold:** bootstrap 3.6%, lognormal-18% 5.3%, lognormal-21% 8.3%.
- **Best, SPY 755/760 × 240 at $0.33:** bootstrap 7.3%, lognormal-18% 9.4% (**+3.7 / +4.1 points**). The 760 bid also showed size 1, too thin for 240 contracts.
- **IWM 285/290 × 234 at $0.22:** +2.7 / +4.7 points.
- **Fails the bar.**

**Decision: HOLD.** Nothing placed. Logged in `data/decisions.csv`.

**Honest status:** Phase 1 now needs SPY +7.3% in 15 sessions; my models put that at about 4–8%. The position pays $120k at SPY ≥ 770 on 31 Dec, and its downside is the remaining ~$8k. Holding keeps that call option on a year-end rally alive. Phase 2 planning starts after 31 Dec from whatever remains.

**Next:** Friday 11 Dec main check runs the first weekly scorecard. FOMC is mid-December.

## 2026-12-11 — Pre-market prep (9:40 pm SGT / 8:40 am US Eastern)

**Account:** PA3U4098Z (paper) confirmed via Composio. Positions unchanged; no open orders.

**10 Dec recap (CPI day): broad sell-off.**
- SPY closed **703.50** (**−2.9%**); QQQ 632.60 (−3.2%); IWM 264.13 (−3.1%).
- The day's high had been about 725; the selling came after my 10:15 am US Eastern check.
- The 10 Dec VIX print wasn't available yet (20.73 on 9 Dec).

**Pre-market:** SPY about **704.5**.

**Spread** (pre-market quotes): 750C 0.47 / 0.51, 770C 0.10 / 0.12, mid ≈ **$0.38**. Sleeve ≈ **$4.8k**: about $2.3k in the spread plus $2.54k cash (−90%). 14 trading days to expiry.

**Odds of SPY ≥ 770** (needs +9.3% in 14 sessions): lognormal about 1–4%.

**Judgement on holding:**
- The spread's remaining value is about $2.3k. Selling it would recover that for Phase 2 but end any chance at the $120k target, which the user has said must be upheld.
- $2.3k doesn't materially change Phase 2's odds against a NZD 5M goal.
- So I keep holding the spread as the only remaining path to $120k, and keep running the rotation test (the sleeve's $2.54k cash counts toward any switch).

### Today's plan (for the 11:15 pm SGT check, Friday)
1. Composio: confirm the `PA` account; save SPY, QQQ and IWM snapshots; run the rescue/rotation test (bar unchanged: ≥ +5 points on both models; execute per rule 2a).
2. **Weekly scorecard:** run `sim/decision_scorecard.py` on today's snapshot and journal the grades.
3. No exit to cash. Next week: FOMC (mid-December), then 31 Dec expiry.

## 2026-12-11 — Main check (11:15 pm SGT / 10:15 am US Eastern), via Composio — and first weekly scorecard

**Account:** PA3U4098Z (paper) confirmed. Positions unchanged; no open orders.

**Snapshot (live quotes, 15:15 UTC):** SPY **703.6** (IEX), flat versus the 703.50 close. QQQ 634.4; IWM 263.85.
- 750C bid 0.42 / ask 0.48; 770C bid 0.05 / ask 0.06. Spread mid ≈ **$0.40**; exit at the natural price **$0.36**.
- Sleeve ≈ **$4.7k** at the natural price ($2.16k spread + $2.54k cash), **−91%**. 14 trading days to expiry.

**Rescue / rotation test** (`2026-12-11_1515Z*`)
- Fair ceiling: 3.9%.
- **Hold:** bootstrap 0.8%, lognormal-18% 1.7%, lognormal-21% 3.4%.
- **Best, IWM 280/290 × 120 at $0.37 (or 285/290 × 236):** bootstrap 2.4%, lognormal-18% 5.3%. That's **+1.6 / +3.6 points**: **fails.**

**Decision: HOLD.** Nothing placed.

**Weekly scorecard** (`sim/decision_scorecard.py` against today's snapshot; path taken = $4,910)
- **All 13 logged decisions (20 Nov – 10 Dec): holding beat the rejected alternative**, by $243 to $3,150.
- That includes **1 Dec**, the one day the 5-point rule fired. Last week's hindsight said switching would have been about $965 better; after this week's fall it would now be **$2,364 worse**. Narrower, more out-of-the-money spreads lost value faster in the sell-off.
- **Calibration:** the bar is not too strict. If anything, the one signal it gave was noise. **Keep the 5-point threshold unchanged.**

**Status:** the odds of reaching $120k by 31 Dec are about 1–3%. The spread stays on as the only path to $120k; maximum further loss about $2.2k. Next week: FOMC.

## 2026-12-14 — Pre-market prep (9:40 pm SGT / 8:40 am US Eastern)

**Account:** PA3U4098Z (paper) confirmed via Composio. Positions unchanged; no open orders.

**11 Dec recap:** SPY closed **705.29** (+0.25%); QQQ 640.57 (+1.3%); IWM 263.25 (−0.3%). VIX closed 23.25 (26.23 on 10 Dec).

**Pre-market:** no SPY print on the IEX feed yet; IWM 264.44 (+0.5%).

**Spread** (pre-market quotes, wide): 750C 0.23 / 0.36, 770C 0.04 / 0.07, mid ≈ **$0.24**. Sleeve ≈ **$4.0k** (about $1.4k spread + $2.54k cash; −92%). 13 trading days to expiry.

**Odds of SPY ≥ 770** (needs +9.2%): lognormal under 1–3%.

**Calendar:** Fed decision this week; 25 Dec market closed; 31 Dec expiry.

### Today's plan (for the 11:15 pm SGT check)
1. Confirm the `PA` account. Save SPY, QQQ and IWM snapshots (SPY strikes 700–770, QQQ 625–690, IWM 260–290). Run the rotation test; bar unchanged at ≥ +5 points on both models, executed per rule 2a.
2. Hold otherwise. The spread is the only path to $120k, with about $1.4k at risk. No exit to cash.

## 2026-12-14 — Main check (11:15 pm SGT / 10:15 am US Eastern), via Composio

**Account:** PA3U4098Z (paper) confirmed. Positions unchanged; no open orders.

**Snapshot (live quotes, 15:15 UTC):** SPY **709.1** (+0.5%); QQQ 646.9 (+1.0%); IWM 264.6.
- 750C bid 0.31 / ask 0.32; 770C bid 0.02 / ask 0.03. Spread mid ≈ **$0.29**; exit at the natural price **$0.28**.
- Sleeve ≈ **$4.2k** (−92%). 13 trading days to expiry.

**Rescue / rotation test** (`2026-12-14_1515Z*`)
- Fair ceiling: 3.5%.
- **Hold:** bootstrap 1.2%, lognormal-18% 2.2%, lognormal-21% 4.2%.
- **Best, SPY 750/755 × 239 at $0.15:** bootstrap 4.2%, lognormal-18% 6.2%. That's **+3.0 / +4.0 points**: **fails.**
- IWM 280/290: +1.1 / +3.0 points.

**Decision: HOLD.** Nothing placed.

**Next:** Fed decision this week.

## 2026-12-15 — Pre-market prep (9:40 pm SGT / 8:40 am US Eastern)

**Account:** PA3U4098Z (paper) confirmed via Composio. Positions unchanged; no open orders.

**14 Dec recap:** SPY closed **697.43** (−1.1%, after trading up to about 709 at my check); QQQ 631.80 (−1.4%); IWM 260.92 (−0.9%).

**Pre-market:** no fresh SPY print on the IEX feed; QQQ about 636.95 (+0.8%).

**Spread** (pre-market quotes, very wide): 750C 0.13 / 0.23, 770C 0.01 / 0.04, mid ≈ **$0.16**. Sleeve ≈ **$3.5k** (about $0.9k spread + $2.54k cash; −93%). 12 trading days to expiry.

**Odds of SPY ≥ 770** (needs +10.4%): **under 1%** on every model.

### Today's plan (for the 11:15 pm SGT check)
- Confirm the `PA` account, save snapshots, and run the rotation test (same bar, same protocol). Hold otherwise.
- The spread's remaining value is under $1k. Selling it gains almost nothing for Phase 2, and holding keeps the only path to $120k.
- **Phase 2 preparation:** starting this week I'll draft the post-31-Dec plan in `STRATEGY.md`, so it's ready to go live on 4 Jan with whatever the sleeve holds (about $2.5–3.5k).

## 2026-12-15 — Rule correction: the 5-point bar couldn't fire at low odds (prompted by the user)

**User asked** why I made no adjustment with the odds under 1%.

**My error**
- The rotation rule required **+5 percentage points on both models**. I set it on 18 Nov, when holding's odds were about 20%.
- Once the sleeve fell to about $3–5k, the **fair ceiling for any position dropped to about 3–4%**, so +5 points became mathematically impossible. The rule kept saying HOLD whatever the alternatives offered.
- Example: on **14 Dec**, SPY 750/755 × 239 scored 4.2% / 6.2% against holding's 1.2% / 2.2%, about **3× the odds**, and was rejected.
- I should have caught this when the odds fell below 5% (about 7–8 Dec).

**Fix: new STRATEGY.md rule 2d**
- When holding's lognormal-18% odds are **below 5%**, rotate if the alternative is **≥ 2× holding's odds AND ≥ +1 point on BOTH models**.
- Execution rule 2a and the depth checks still apply. `sim/rotation_check.py` now applies this automatically.
- Re-run on the 14 Dec snapshot, it flags 750/755 (and 745/760, 750/760) as ROTATE.

**Today (9:39 am US Eastern, via Composio, PA3U4098Z):**
- SPY 700.0; the sleeve is about $3.4k (spread about $0.07 by marks plus $2.54k cash).
- The option quotes 9 minutes after the open were **not sane**: the 755C (0.11 / 0.12) was quoted above the 750C (0.06 / 0.07). Not traded on.
- The **11:15 pm SGT main check** (10:15 am US Eastern) will run the test on settled quotes under rule 2d, and execute if it says ROTATE. The check-in prompt is updated to do this and to reject crossed quotes.

## 2026-12-15 — Main check (11:15 pm SGT / 10:15 am US Eastern) — first run under low-odds rule 2d

**Account:** PA3U4098Z (paper) confirmed. Positions unchanged; no open orders.

**Snapshot (15:15 UTC):** SPY **694.1** (−0.5%); QQQ 630.8; IWM 259.0.
- 750C bid 0.06 / ask 0.07; 770C bid 0.01 / ask 0.02. Exit value at the natural price is **$0.04 per spread**.
- Sleeve ≈ **$2.8k** ($240 spread + $2,540 cash; −94%). 12 trading days to expiry.

**Quote sanity:** SPY 760C (0.07 / 0.08) was quoted above 755C (0.01 / 0.02), and IWM 290C (0.05 / 0.06) above 285C (0.01 / 0.03). Those strikes are excluded; the test ran only on consistent strikes.

**Rotation test** (`2026-12-15_1515Z*`, rule 2d active since holding's lognormal-18% odds are under 5%)
- Fair ceiling: **2.3%**.
- **Hold:** bootstrap 0.1%, lognormal-18% 0.4%, lognormal-21% 1.2%.
- **Best, SPY 750/765 × 79 at $0.06:** bootstrap 0.3%, lognormal-18% 0.7%. That's 3× / 1.75× holding, but only **+0.2 / +0.3 points**: **fails** the ≥ 1-point floor.
- Why so little: turning $2.8k into $120k needs about a 43× payoff, which only spreads ending around 760+ can give. Every candidate still needs SPY up about 9–10%, so no structure moves the odds meaningfully.

**Decision: HOLD.** Nothing placed.

**Assessment:** the low-odds rule is now in place. Today it confirms that the cash left can't buy a materially better chance. Phase 1 is effectively decided unless SPY rallies about 10% by 31 Dec. Next step: write the Phase 2 plan this week.

## 2026-12-16 — Pre-market prep (9:40 pm SGT / 8:40 am US Eastern)

**Account:** PA3U4098Z (paper) confirmed via Composio. Positions unchanged; no open orders.

**15 Dec recap:** SPY closed **688.57** (−1.3%); QQQ 626.53 (−0.8%); IWM 256.57 (−1.7%). SPY is 11.6% below its 52-week high.

**Spread** (pre-market quotes, wide and partly unreliable: 770C 0.07 / 0.12 is quoted close to 750C 0.13 / 0.15): worth about $0.05 or less. Sleeve ≈ **$2.8k** (−94%). 11 trading days to expiry.

**Odds of SPY ≥ 770** (needs +11.8%): effectively nil (≈ 0.1%).

**Calendar:** the Fed's December decision is expected around today (2:00 pm US Eastern, 3:00 am SGT), after the main check.

### Today's plan (for the 11:15 pm SGT check)
- Confirm the `PA` account; save sane-quote snapshots; run the rotation test (rule 2d). Expect HOLD: the fair ceiling at $2.8k is about 2%.
- Hold otherwise. The spread has almost no value left to recover; holding keeps the only path to $120k.
- **Phase 2 plan** to be drafted this week in `STRATEGY.md`.

## 2026-12-16 — Main check (11:15 pm SGT / 10:15 am US Eastern): rotated, after a false signal from a bad quote

**Account:** PA3U4098Z (paper) confirmed before any order. No open orders at start.

**Snapshot (15:15 UTC):** SPY **691.8**; QQQ 635.13; IWM 256.47. Spread 750C 0.06 / 0.07, 770C 0.01 / 0.02. Sleeve ≈ **$2.78k** at the natural exit price. 11 trading days left.

**Rotation test** (`2026-12-16_1515Z*`, rule 2d): holding scored 0.1% / 0.2% / 0.7% (bootstrap / lognormal-18% / lognormal-21%). Best was **IWM 275/280 × 237 at $0.04**, scoring 1.6% / 4.5% / 7.3%, so the script said **ROTATE**.

**What happened, in order (all times UTC):**
1. **15:17:05: closed SPY 750/770 × 60** (multi-leg limit, $0.04 credit). **Filled at a $0.05 credit** (750C sold at 0.09, 770C bought at 0.04): **+$300**. The sleeve was $2,840 in cash.
2. **15:17:38: opened IWM 275/280 × 237 at a $0.04 limit.** No fill. Replaced it at $0.05 at 15:19; still no fill.
3. **15:20: re-quoted.** The 280C was really **0.03 / 0.04**, not 0.11 / 0.13, so the spread cost about **$0.17**. The $0.04 price was a **bad quote** on the 280C, which was the highest strike in the IWM snapshot with nothing above it to check against. The paper engine wouldn't fill against it. **Cancelled the IWM order.**
4. **Diagnosis:** my hand filter only removed outright inversions. The bad quote was a near-inversion on the edge strike. **I added an automatic convexity filter to `rotation_check.py` (new rule 2e).** Re-run with the filter, the 15:15 snapshot **gives HOLD**: the best valid alternative was SPY 745/750, +0.7 / +1.4 points, which fails the 1-point floor on the bootstrap. **So the close was triggered by a data error.** It cost nothing: the close filled above the natural price, and the old spread's odds were about nil anyway.
5. **Rule 2a: don't leave the sleeve in cash.** Re-swept SPY, QQQ and IWM at 15:20 (`2026-12-16_1520Z*`). With cash at 0%, the best valid spread was **SPY 740/750**, scoring **0.8% / 1.6% / 3.3%**. That's better than the old 750/770's 0.1% / 0.2% / 0.7%, because it pays at SPY 750 rather than 770.
   - The 740C quote in that sweep (0.16 / 0.17) was also off; it was 0.26 / 0.28 a minute later. I re-quoted and **resized to 120 × at a $0.23 limit** so that a win still reaches $120k.
6. **15:21:38: filled 120 × SPY 31-Dec 740/750 at a $0.14 net debit** (740C bought at 0.23, 750C sold at 0.09). **Cost $1,680.**

**New position:** long 120 × SPY 261231 740/750 call spreads, plus **$1,160** cash.
- **If SPY ≥ 750 on 31 Dec** (+8.4% from 691.8), the sleeve is **$121,160**: the target.
- Breakeven: SPY 740.14. Maximum loss: $1,680. Sleeve now ≈ **$2.8k**.

**Assessment:** the end result is reasonable. The new spread has better odds than the one it replaced (it needs SPY at 750, not 770). But the route there was a false signal from bad data. Fixes: the rule-2e filter, re-quoting before every opening order, and treating a resting multi-leg order as a sign of a bad quote. `data/decisions.csv` records this row as `yes*`, a signal from bad data.
- **Scorecard note:** `decision_scorecard.py` grades SPY strikes only, and the IWM signal row is skipped. From now on the "path taken" is the 740/750 position.

**Fed:** the decision is due at 2:00 pm US Eastern, after this check. The position is held through it.

## 2026-12-17 — Pre-market prep (9:40 pm SGT / 8:40 am US Eastern)

**Account:** PA3U4098Z (paper) confirmed. Positions match the plan: long 120 × SPY 740C, short 120 × 750C (31 Dec). No open orders.

**16 Dec recap:** SPY closed **696.15** (+1.1%); QQQ 638.94 (+2.0%); IWM 258.54 (+0.8%). VIX 25.4 at the 15 Dec close (the latest available).
- **Pre-market** (IEX, 8:30–8:35 am US Eastern): QQQ 648.9 (+1.6%), IWM 260.17 (+0.6%). Futures are up on a chip rally ahead of Micron's results after the close. No SPY pre-market print on IEX; it's likely about +1%, near 703.

**News and calendar:**
- Data due: jobless claims and housing starts (8:30 am), then the Michigan sentiment survey on Friday. No tier-1 releases.
- The ECB raised rates by 25 bp; the Bank of England held. The Fed's Hammack says "a few more" hikes are needed. Goldman moved its Fed-hike forecast to January.
- Higher rates are the macro headwind; the chip rally is the tailwind.

**Spread:** pre-market quotes are wide (740C 0.30 / 0.38, 750C 0.16 / 0.23). Mid ≈ **$0.15–0.20**, so the sleeve is ≈ **$3.0–3.6k**. Alpaca marks it at $0.16 (equity $53,059).

**Odds of SPY ≥ 750 by 31 Dec** (from about 703, +6.7%, 10 trading days): lognormal 3.6% at 18% volatility, 6.0% at 21%, 8.6% at 24% (near today's VIX). The bootstrap is likely about 2%. The fair ceiling at $3.3k is about 2.7%.

### Today's plan (for the 11:15 pm SGT check)
- Confirm the `PA` account; save SPY/QQQ/IWM snapshots with strikes up to 770 / 700 / 290, so the top strike can be validated; run `rotation_check.py` (rule 2e filter on).
- **Hold by default.** The 740/750 needs SPY +7%. Rotate only if the filtered test says ROTATE and a fresh re-quote confirms the debit (rule 2e).
- **Triggers:**
  - SPY ≥ 720: the spread should be worth about $1+. Re-run the test, since a nearer spread may now beat holding on the 5-point rule (holding's lognormal-18% odds would be over 5%).
  - SPY ≥ 745 late in the month: start working the take-profit (spread ≥ $9.70).
  - SPY ≤ 685: holding is near nil. Rule 2d applies; expect HOLD unless a cheaper valid spread doubles the odds.
- **31 Dec window:** if the spread is in the money but below max on the last day, close before the bell.
- Phase 2 plan still to be drafted this week.

## 2026-12-17 — Main check (11:15 pm SGT / 10:15 am US Eastern): strong rally, hold

**Account:** PA3U4098Z (paper) confirmed. Positions match: long 120 × 740C, short 120 × 750C (31 Dec). No open orders.

**Snapshot (15:15 UTC):** SPY **712.43** (+2.3% on the day, a chip-led rally); QQQ 659.3 (+3.2%); IWM 263.2 (+1.8%).
- 740C bid 0.90 / ask 0.92; 750C bid 0.34 / ask 0.35. The spread exits at **$0.55** at the natural price and is marked at $0.59 (entry $0.14).
- Sleeve ≈ **$7.8k** at the natural price, ≈ $8.2k at marks (account equity $58,219), up from $2.8k yesterday. 10 trading days left.

**Rotation test** (`2026-12-17_1515Z*`): fair ceiling 6.5%.
- **Hold:** bootstrap **4.2%**, lognormal-18% **7.6%**, lognormal-21% **11.0%**. Since lognormal-18% is now above 5%, the normal **5-point rule** applies again instead of rule 2d.
- **Best, IWM 275/280 × 236 at $0.24:** 6.4% / 10.5% / 14.2%, which is **+2.2 / +2.9 points**: fails. The best SPY alternatives score below holding.
- **Filter note:** the rule-2e filter dropped SPY 770 (0.11 / 0.12, priced above 765) and also our own 750 strike. The 750 mid was $0.0025 over the tolerance line, which looks like a borderline case rather than a bad quote. Holding's value uses the raw quotes, so it isn't affected; only 750-strike alternatives were left out. I'll watch whether the $0.01 tolerance is too tight.

**Decision: HOLD.** Nothing placed.

**Assessment:** yesterday's switch to 740/750 is paying off. The spread is up about 4× from its $0.14 entry, and the odds of reaching the goal are up from about 1–3% to 4–11%. SPY needs another +5.3% to reach 750. Take-profit is at a spread of $9.70 or more.

## 2026-12-18 — Pre-market prep (9:40 pm SGT / 8:40 am US Eastern)

**Account:** PA3U4098Z (paper) confirmed. Positions match: long 120 × 740C, short 120 × 750C (31 Dec). No open orders.

**17 Dec recap:** SPY closed **719.14** (**+3.3%**), its second strong day; QQQ 667.39 (+4.5%); IWM 264.92 (+2.5%). VIX 23.8 (16 Dec, the latest available).
- The spread closed with marks of about **$1.00** (740C 1.40, 750C 0.40). The sleeve was ≈ **$13.1k** at the close (account equity $63,139), its best level since early December.

**Overnight / pre-market:** futures are slipping after **Micron's** weaker sales outlook, which cooled the AI rally; Nike also fell after results.
- Pre-market option quotes are wide: 740C 1.10 / 1.30, 750C 0.38 / 0.50. Mid ≈ **$0.76**; natural ≈ $0.60. The sleeve is ≈ **$8.4–10.3k** on these quotes; Alpaca marks it at $59.7k equity, i.e. ≈ $9.7k.

**Calendar:** Michigan sentiment survey today (10:00 am). Next week has **GDP and PCE on 23 Dec** (high importance) and Christmas on 25 Dec, when the market is closed.

**Odds of SPY ≥ 750 by 31 Dec** (9 trading days): from about 716 (+4.7%), lognormal 8.6% at 18% volatility, 12.1% at 21%, 15.3% at 24%. From 719 they are 10.8% / 14.5% / 17.7%.

### Today's plan (for the 11:15 pm SGT check; Friday, so it includes the weekly scorecard)
- Confirm the `PA` account; save SPY/QQQ/IWM snapshots with strikes to 770 / 700 / 290; run `rotation_check.py`. The 5-point rule applies, since holding's lognormal-18% odds are above 5%.
- **Hold by default.** The 740/750 is now the right structure; a switch needs +5 points on both models.
- **Triggers:**
  - SPY 720–735: at this level a nearer, wider spread such as 730/750 can beat holding. Check the test's output closely; act only on ROTATE with a confirming re-quote (rule 2e).
  - SPY ≥ 745: start working the take-profit (spread ≥ $9.70, sleeve ≥ $117k). Before then, consider a partial lock-in only if the odds math favours it.
  - SPY ≤ 700: holding's odds fall back under 5%; rule 2d applies.
- **Weekly scorecard:** run `python3 sim/decision_scorecard.py` on tonight's snapshot and journal the grades. Fix the scorecard so it understands the 16 Dec rotation (it assumes the original 750/770 path) if needed.
- **31 Dec window:** if in the money but below max on the last day, close before the bell.

## 2026-12-18 — Main check (11:15 pm SGT / 10:15 am US Eastern) + weekly scorecard: hold

**Account:** PA3U4098Z (paper) confirmed. Positions match: long 120 × 740C, short 120 × 750C. No open orders.

**Snapshot (15:15 UTC):** SPY **719.34** (flat; it held Thursday's +3.3% despite the Micron dip in futures); QQQ 666.9; IWM 266.3.
- 740C 1.29 / 1.33, 750C 0.30 / 0.32. The spread exits at **$0.97** at the natural price; marked at $0.98.
- Sleeve ≈ **$12.8k** at the natural price, ≈ **$13.2k** at marks (account equity $62,899; **−74%**). 9 trading days left.

**Rotation test** (`2026-12-18_1515Z*`): fair ceiling 10.7%.
- **Hold:** bootstrap **6.8%**, lognormal-18% **11.0%**, lognormal-21% **14.6%**.
- **Best, IWM 275/280 × 236 at $0.44:** 10.2% / 14.1% / 17.9%, so **+3.4 / +3.1 points**: fails the 5-point bar. Every SPY alternative scores at or below holding.
- The quote filter dropped SPY 755 (0.21 / 0.22, above the line between 750 and 760), 765 and 770, which are inverted against 760. Holding uses the raw quotes.

**Decision: HOLD.** Nothing placed.

### Weekly scorecard (`decision_scorecard.py` vs today's snapshot)
- **Path taken:** hold 750/770 to 16 Dec, then 740/750 × 120. **Worth $13,160** today at mids.
- **All 16 graded past decisions (20 Nov – 15 Dec): the actual path beats the rejected alternative**, by $8.4k–12.5k each, including the 1 Dec signal I didn't execute.
- **Counterfactual 1, never rotating on 16 Dec:** 60 × 750/770 at mids (0.31 − 0.085) plus $2,540 cash = **≈ $3.9k**. The 16 Dec switch, although it started from a bad quote, has **added ≈ $9.3k**, mainly because 740/750 pays at 750 rather than 770.
- **Counterfactual 2, the IWM signal rows** (the script grades SPY strikes only, so I graded these by hand at today's IWM 275/280 mid of 0.415):
  - 16 Dec at the phantom $0.04: ≈ $11.7k.
  - 17 Dec at $0.24: ≈ $11.9k.
  - Both are below the $13.2k actual. Holding the SPY spread was right both times.
- **Calibration:** in five weeks the 5-point rule has never been wrong to reject a switch, so no change. The one switch that mattered came from the low-odds rule 2d, which only applies when odds are below 5%. I'll keep both.
- **Tooling to-do:** teach `decision_scorecard.py` to grade IWM/QQQ alternatives from their own snapshots.

**Assessment:** the sleeve has recovered from about $2.8k to about $13k in three sessions. SPY needs another +4.3% to reach 750 by 31 Dec. Take-profit stays at a spread value of $9.70 or more. Next week: GDP and PCE on 23 Dec; closed 25 Dec.

## 2026-12-21 — Pre-market prep (9:40 pm SGT / 8:40 am US Eastern)

**Account:** PA3U4098Z (paper) confirmed. Positions match: long 120 × 740C, short 120 × 750C (31 Dec). No open orders.

**18 Dec (Friday) recap:** SPY closed **727.39** (+1.15%), its third up day in a row and 6.6% below its October high; QQQ 677.90 (+1.6%); IWM 266.81 (+0.7%). **VIX fell to 17.4** from 25.4 on 15 Dec.

**Pre-market:** futures are edging up on chips and megacaps; QQQ 679.5 on IEX (+0.2%). The holiday-shortened week has GDP and PCE on 23 Dec, early closes around Christmas, and the market closed on 25 Dec.

**Spread** (pre-market quotes: 740C 3.10 / 3.35, 750C 0.80 / 0.85): natural ≈ **$2.25**, mid ≈ $2.40. **Sleeve ≈ $28–30k**; Alpaca marks it at $76.7k equity, i.e. ≈ $26.7k (−47%).

**Odds of SPY ≥ 750 by 31 Dec** (8 trading days, including today): from 727.4 (+3.1%), lognormal 12.6% at 15% volatility, 17.0% at 18%, 20.7% at 21%. From 730 they are 15.6% / 20.0% / 23.5%.

### Today's plan (for the 11:15 pm SGT check)
- Confirm the `PA` account; save SPY/QQQ/IWM snapshots with strikes to 775 / 710 / 290; run `rotation_check.py` (5-point rule).
- **Hold by default.** The sleeve is now big enough that nearer spreads might also reach $120k. The test sizes each alternative to land on $120k, so it will show whether a 735/750 or 730/745 adds 5 points or more.
- **Triggers:**
  - SPY ≥ 740: the spread is worth about $5+ and the sleeve ≈ $60k+. Re-run with care; a switch to a nearer spread (needs fewer points from here) could qualify.
  - SPY ≥ 748 near 30–31 Dec, or spread ≥ $9.70: **take profit** (sleeve ≥ $117k).
  - SPY ≤ 715: the odds drop toward 7%. Re-run, but expect hold.
- **31 Dec window:** if in the money but below max on the last day, close before the bell. Dates: 24 Dec probably closes early (1 pm US Eastern), after our check; 25 Dec is closed.
- **Phase 2 plan:** still owed. Draft it this week regardless of how Phase 1 ends.

## 2026-12-21 — Main check (11:15 pm SGT / 10:15 am US Eastern): hold

**Account:** PA3U4098Z (paper) confirmed. Positions match: long 120 × 740C, short 120 × 750C. No open orders.

**Snapshot (15:15 UTC):** SPY **730.33** (+0.4%); QQQ 674.9 (−0.4%); IWM 266.5.
- 740C 2.56 / 2.62, 750C 0.57 / 0.59. The spread exits at **$1.97** at the natural price; marked at $1.97.
- Sleeve ≈ **$24.8k** (account equity $74,779; **−50%**). 8 trading days left, including today.

**Rotation test** (`2026-12-21_1515Z*`): fair ceiling 20.7%.
- **Hold:** bootstrap **17.5%**, lognormal-18% **20.4%**, lognormal-21% **23.9%**. Holding is now essentially at the fair ceiling, so the bet is efficient.
- **Best alternatives:**
  - **IWM 270/275 × 234:** 20.6% / 23.9%, so **+3.1 / +3.5 points**: fails.
  - **QQQ 695/700 × 225:** 18.1% / 25.5%, so +0.6 / +5.1 points. It passes only on lognormal-18%, so it fails; the bootstrap doesn't agree.
- The quote filter excluded SPY 765 and 775, QQQ 670 and 710, and IWM 285 and 290.

**Decision: HOLD.** Nothing placed.

**Assessment:** SPY needs +2.7% more, to 750, by 31 Dec. GDP and PCE on 23 Dec are the next big tests. Take-profit at a spread of $9.70 or more.

## 2026-12-22 — Pre-market prep (9:40 pm SGT / 8:40 am US Eastern)

**Account:** PA3U4098Z (paper) confirmed. Positions match: long 120 × 740C, short 120 × 750C (31 Dec). No open orders.

**21 Dec recap:** SPY closed **731.48** (+0.6%), its fourth up day in a row; QQQ 677.99 (flat); IWM 267.59 (+0.3%). VIX 17.4 (18 Dec, the latest available).
- The spread closed with marks of $2.20 (740C 2.80, 750C 0.60). The sleeve was ≈ $27.6k (equity $77,539).

**Pre-market:** futures are lower, with **Nasdaq futures down about 1%**. Congress passed **new chip export curbs on China**, rekindling AI jitters and the risk of Beijing retaliating. SPY is probably set to open about −0.7%, near 725.
- Spread on pre-market quotes (740C 1.74 / 1.98, 750C 0.37 / 0.41): natural ≈ **$1.33**, mid ≈ $1.47. **Sleeve ≈ $17–19k**; Alpaca marks it at $67.1k equity, i.e. ≈ $17.1k.

**Calendar:** money supply (H.6) today. **GDP and PCE tomorrow, 23 Dec (high importance).** Jobless claims on 24 Dec, which is likely an early close. Closed 25 Dec.

**Odds of SPY ≥ 750 by 31 Dec** (7 trading days): from 725 (+3.4%), lognormal 8.8% at 15% volatility, 12.9% at 18%, 16.6% at 21%. From 731.5 they are 15.9% / 20.3% / 23.8%.

### Today's plan (for the 11:15 pm SGT check)
- Confirm the `PA` account; save SPY/QQQ/IWM snapshots with strikes to 775 / 710 / 290; run `rotation_check.py`. The 5-point rule applies (holding's lognormal-18% odds are above 5%).
- **Hold by default.** A dip on chip-policy news doesn't change the structure. Holding should stay near the fair ceiling.
- **Triggers:**
  - SPY ≤ 715: the odds fall below 8%. Re-run carefully; IWM and QQQ alternatives were within about 3 points yesterday.
  - SPY ≥ 745: start watching the take-profit (spread ≥ $9.70).
  - The spread is now worth ≈ $17k. That's not enough to lock in a profit that matters for the goal, so no partial exits (bold-play logic).
- **31 Dec window:** if in the money but below max on the last day, close before the bell.
- **Phase 2 plan:** to be drafted this week.

## 2026-12-22 — Main check (11:15 pm SGT / 10:15 am US Eastern): hold

**Account:** PA3U4098Z (paper) confirmed. Positions match: long 120 × 740C, short 120 × 750C. No open orders.

**Snapshot (15:15 UTC):** SPY **727.4** (−0.6%, on the chip export curbs); QQQ 666.95 (−1.6%); IWM 266.4 (−0.4%).
- 740C 1.41 / 1.44, 750C 0.29 / 0.31. The spread exits at **$1.10** at the natural price; marked at $1.20.
- Sleeve ≈ **$14.4k** at the natural price, ≈ $14.5k at marks (account equity $65,539; **−71%**). 7 trading days left, including today.

**Rotation test** (`2026-12-22_1515Z*`): fair ceiling 12.0%.
- **Hold:** bootstrap **12.3%**, lognormal-18% **15.4%**, lognormal-21% **19.1%**.
- **Best, QQQ 690/695 × 237 at $0.54:** bootstrap 12.4%, lognormal-18% 21.3%, so **+0.1 / +5.9 points**: fails.
  - Only the volatility-scaled lognormal model favours it. That model's known bias (rule 2c) inflates higher-volatility funds after a sell-off, and the bootstrap sees no edge.
- The quote filter excluded SPY 725 and 775, QQQ 710, and IWM 285 and 290.

**Decision: HOLD.** Nothing placed.

**Assessment:** the sleeve is back from ≈ $28k to ≈ $14k on one chip-policy day. That's expected for a near-expiry spread: the 740/750 makes or loses about $2.5k per SPY point near 735. SPY needs +3.1% to reach 750. GDP and PCE tomorrow are the next catalyst.

## 2026-12-23 — Pre-market prep (9:40 pm SGT / 8:40 am US Eastern)

**Account:** PA3U4098Z (paper) confirmed. Positions match: long 120 × 740C, short 120 × 750C (31 Dec). No open orders.

**22 Dec recap:** SPY closed **728.70** (−0.4%, after chip export curbs); QQQ 669.19 (−1.3%); IWM 265.58 (−0.8%). VIX 17.0 (21 Dec).
- The spread closed with marks of $1.33 (740C 1.60, 750C 0.27). The sleeve was ≈ $17.1k (equity $67,099).

**Today:** **November PCE inflation and GDP** at 8:30 am US Eastern. These were released around now; the expected result is core PCE edging lower, leaving the Fed's hawkish outlook intact. S&P futures were roughly flat (+0.1%) before the release.
- Pre-market quotes: 740C 1.64 / 1.83, 750C 0.22 / 0.26. Natural ≈ **$1.38**, mid ≈ $1.50. **Sleeve ≈ $17.7–19.2k** (−63% to −65%).
- 24 Dec probably closes early (1 pm US Eastern); 25 Dec is closed. **6 trading days left, including today.**

**Odds of SPY ≥ 750 by 31 Dec** from 728.7 (+2.9%): lognormal **10.7%** at 15% volatility, **15.0%** at 18%, **18.7%** at 21%.

### Today's plan (for the 11:15 pm SGT check)
- Confirm the `PA` account; save SPY/QQQ/IWM snapshots with strikes to 775 / 710 / 290; run `rotation_check.py` (5-point rule).
- **Hold by default.** The PCE reaction decides the day: a soft print favours the rally; a hot one hurts.
- **Triggers:**
  - SPY ≥ 740: the spread is worth about $5; watch the take-profit path.
  - SPY ≤ 715: re-run carefully. Yesterday QQQ was +5.9 points on lognormal-18% but the bootstrap disagreed.
  - Spread ≥ $9.70: take profit.
- **31 Dec window:** if in the money but below max on the last day, close before the bell.
- **Tomorrow, 24 Dec:** the check at 11:15 pm SGT is 10:15 am US Eastern, before the probable 1 pm early close. Run it normally.
- **Phase 2 plan:** draft it tomorrow, so it's ready whatever happens on 31 Dec.

## 2026-12-23 — Main check (11:15 pm SGT / 10:15 am US Eastern), after PCE and GDP: hold

**Account:** PA3U4098Z (paper) confirmed. Positions match: long 120 × 740C, short 120 × 750C. No open orders.

**Snapshot (15:15 UTC):** SPY **729.9** (+0.2% after PCE and GDP; a muted reaction); QQQ 672.1 (+0.4%); IWM 265.2 (−0.2%).
- 740C 1.52 / 1.56, 750C 0.26 / 0.27. The spread exits at **$1.25** at the natural price; marked at $1.28.
- Sleeve ≈ **$16.2k** (account equity $66,499; **−68%**). 6 trading days left, including today.

**Rotation test** (`2026-12-23_1515Z*`): fair ceiling 13.5%.
- **Hold:** bootstrap **13.9%**, lognormal-18% **16.4%**, lognormal-21% **20.1%**.
- **Best, QQQ 690/695 × 240 at $0.67:** 15.8% / 24.3%, so **+1.9 / +7.9 points**: fails, because the bootstrap gain is below 5.
  - This is the second day running that QQQ wins only on the volatility-scaled lognormal model (rule 2c bias).
- The quote filter excluded SPY 765 and 770, QQQ 710, and IWM 285.

**Decision: HOLD.** Nothing placed.

**Assessment:** SPY needs +2.8% to reach 750 in 6 sessions; the holiday-thin tape could go either way. Take-profit at a spread of $9.70 or more. Tomorrow's check runs before the probable 1 pm US Eastern early close.

## 2026-12-24 — Pre-market prep (9:40 pm SGT / 8:40 am US Eastern), Christmas Eve

**Account:** PA3U4098Z (paper) confirmed. Positions match: long 120 × 740C, short 120 × 750C (31 Dec). No open orders.

**23 Dec recap:** November PCE came in **hotter than expected**, but stocks rallied anyway.
- SPY closed **734.44** (+0.8%); QQQ 677.26 (+1.2%); IWM 266.77 (+0.4%).
- The spread closed with marks of $2.29 (740C 2.79, 750C 0.50). The sleeve was ≈ $28.6k (equity $78,619).

**Today:** half-day session; US stocks close at **1 pm US Eastern** (2 am SGT). Christmas Day (25 Dec) is closed. QQQ is trading 679.1 pre-market (+0.3%); futures are firmer.
- Pre-market quotes: 740C 2.82 / 3.05, 750C 0.38 / 0.47. Natural ≈ **$2.35**, mid ≈ $2.51.
- **Sleeve ≈ $29.4–31.3k** (−37% to −41%). **5 trading days left**, including today (24, 28, 29, 30 and 31 Dec).

**Odds of SPY ≥ 750 by 31 Dec** from 734.44 (+2.1%): lognormal **16.1%** at 15% volatility, **20.4%** at 18%, **23.9%** at 21%. From 736: 18.6%, 22.9%, 26.2%.

### Today's plan (for the 11:15 pm SGT check, 10:15 am US Eastern, before the 1 pm close)
- Confirm the `PA` account; save SPY/QQQ/IWM snapshots with strikes to 775 / 715 / 290; run `rotation_check.py` (5-point rule).
- **Hold by default.** The position is gaining as SPY approaches the long strike.
- **Triggers:**
  - SPY ≥ 740: the spread is worth about $5–6, and the sleeve about $60–70k.
  - SPY ≤ 725: re-run the rotation test carefully.
  - Spread ≥ $9.70: take profit (needs SPY near 750 with little time value left).
- **Weekly scorecard:** today is the week's last check-in (25 Dec is closed), so run `decision_scorecard.py` tonight and journal the grades.
- **31 Dec window:** if in the money but below max on the last day, close before the bell.
- **Phase 2 plan:** draft it tonight after the check.

## 2026-12-24 — Main check (11:15 pm SGT / 10:15 am US Eastern), Christmas Eve half-day: hold; SPY at the long strike

**Account:** PA3U4098Z (paper) confirmed. Positions match: long 120 × 740C, short 120 × 750C. No open orders.

**Snapshot (15:15 UTC):** SPY **739.9** (+0.7% today; +1.7% in two sessions); QQQ 682.9 (+0.8%); IWM 268.7 (+0.7%).
- 740C 4.15 / 4.20, 750C 0.81 / 0.83. The spread exits at **$3.32** at the natural price; marked at $3.48.
- Sleeve ≈ **$41.0k** (account equity $92,899; **−18%** against the $50k start). That's up from $16.2k at yesterday's check.
- 5 trading days left, including today.

**Rotation test** (`2026-12-24_1515Z*`): fair ceiling 34.2%.
- **Hold:** bootstrap **28.5%**, lognormal-18% **29.6%**, lognormal-21% **32.3%**.
- **Best, QQQ 690/695 × 221 at $1.42:** 29.8% / 34.4%, so **+1.3 / +4.8 points**: fails both.
- The quote filter excluded SPY 725, 770 and 775; QQQ 715; IWM 260 and 290.

**Decision: HOLD.** Nothing placed. Take-profit needs a spread of $9.70 or more (SPY ≈ 750 near expiry).

### Weekly scorecard (`decision_scorecard.py` on 2026-12-24_1515Z, SPY 739.9)
- **Path taken:** 740/750 × 120 + cash = **$41,420**.
- **SPY alternatives, 20 Nov–15 Dec:** 16 graded, all **"hold was right"**, by $27.5k–38.2k each.
  - Holding the original 750/770 × 60 would be worth ≈ 60 × (4.15 − 0.09) × 100 ≈ $24.4k. The 16 Dec rotation into 740/750 has added ≈ $17k so far.
- **16–24 Dec rows** (the alternatives were QQQ/IWM), graded by hand:
  - 23 Dec QQQ 690/695 × 240 at $0.67: now 240 × (2.58 − 1.22) × 100 ≈ $32.6k, so −$8.8k against holding.
  - 22 Dec QQQ 690/695 × 237: ≈ −$9k.
  - The 16 Dec IWM signal (bad quote) lost to holding.
- **Verdict:** the 5-point rule's strictness is still vindicated. The lognormal-18% bias toward QQQ (rule 2c) produced near-misses on 22–23 Dec that would have lost money. **No recalibration.**
- **Tooling to-do** (unchanged): teach the scorecard to grade QQQ/IWM rows automatically.

**Phase 2:** the operating plan is now drafted in `STRATEGY.md`. It covers both outcomes: Case A (hit, leveraged core + convexity) and Case B (missed, staged bold play toward $120k in 2027 first). Check-ins go weekly once Phase 1 settles.

**Next:** Mon 28 Dec (no check on 25 Dec, a holiday). 4 sessions remain after today.

## 2026-12-25 — Pre-market: market holiday (Christmas)
Market closed. PA3U4098Z (paper) confirmed; positions unchanged at 120 × 740/750. Marks are $3.29 (740C 3.86, 750C 0.57), equity $90,619. No check today; next check is Mon 28 Dec.

## 2026-12-25 — Main check: market holiday (Christmas)
Market closed, so no trade is possible. The position is unchanged (confirmed at 13:40 UTC on PA3U4098Z). Decision: hold by default. No row was added to decisions.csv (no quotes). Next check is Mon 28 Dec, with 4 sessions left.

## 2026-12-28 — Pre-market prep (9:40 pm SGT / 8:40 am US Eastern)

**Account:** PA3U4098Z (paper) confirmed. Positions match: long 120 × 740C, short 120 × 750C (31 Dec). No open orders.

**24 Dec recap (half-day):** SPY closed **740.23** (+0.8%); QQQ 680.84 (+0.5%); IWM 268.07 (+0.5%).
- The spread closed with marks of $3.32 (740C 3.89, 750C 0.57). The sleeve was ≈ $41k.

**Weekend and today:** US stock futures are **lower** after **US strikes on Cuba** and looming chip curbs. QQQ is trading 675.4 pre-market (−0.8%); SPY implied ≈ 735–736 (−0.6%).
- Pre-market quotes: 740C 2.43 / 2.61, 750C 0.26 / 0.31. Natural ≈ **$2.12**, mid ≈ $2.24.
- **Sleeve ≈ $26.6–28.0k.** Account equity marks $76,819.
- **4 trading days left** (28, 29, 30 and 31 Dec).
- No tier-1 US data today. This week is light: jobless claims are probably on Wednesday because of the New Year holiday.

**Odds of SPY ≥ 750 by 31 Dec:**
| SPY | 15% vol | 18% vol | 21% vol |
|---|---|---|---|
| 740.23 (Thursday close) | 24.4% | 28.2% | 31.0% |
| 735.5 (implied today) | 15.1% | 19.5% | 23.0% |

### Today's plan (for the 11:15 pm SGT check)
- Confirm the `PA` account; save SPY/QQQ/IWM snapshots with strikes to 775 / 715 / 290; run `rotation_check.py` (5-point rule).
- **Hold by default.**
- **Triggers:**
  - The geopolitical gap is the risk. If SPY ≤ 725, re-run the rotation test carefully. Rule 3 (rescue rotation) is blocked because fewer than 8 trading days remain, so only rules 2 and 2d apply.
  - SPY ≥ 745: the spread is worth about $5.5–6.5; watch the take-profit path.
  - Spread ≥ $9.70: take profit.
- **31 Dec window:** if in the money but below max on the last day, close before the bell.
  - Plan the 30 Dec check to stage the exit. On 31 Dec, the 11:15 pm SGT check is 10:15 am US Eastern. If the spread is ≥ $9.70 by then, close; if SPY is between 740 and 750, close before the bell (rule 1 / 31-Dec rule).

## 2026-12-28 — Main check (11:15 pm SGT / 10:15 am US Eastern): **ROTATED** SPY 740/750 → **QQQ 685/690**

**Account:** PA3U4098Z (paper) confirmed before each order.

**Snapshot (15:15 UTC):** SPY **737.5** (−0.4%; futures were weak after US strikes on Cuba and looming chip curbs); QQQ 676.8 (−0.6%); IWM 268.0.
- 740C 2.55 / 2.56, 750C 0.26 / 0.27. The spread exits at $2.28 at the natural price, so the sleeve is ≈ $28.5k. 4 trading days left.

**Rotation test** (`2026-12-28_1515Z*`): fair ceiling 23.8%.
- **Hold SPY 740/750:** bootstrap 19.6%, lognormal-18% 22.9%, lognormal-21% 26.3%.
- **QQQ 685/690 × 229 at $0.99:** 25.1% / 31.1% / 33.6%, so **+5.5 / +8.2 points → ROTATE** (rule 2, both models ≥ 5).

**Rule 2e checks before acting:**
- Re-quoted at 15:16 UTC and re-ran the test (`2026-12-28_1516Z*`). **QQQ 685/690 at $1.00:** 25.7% / 31.4% against holding's 20.0% / 23.3%, so **+5.7 / +8.1 points: confirmed.** Debit within 1% of the snapshot.
- Quote sanity: 685 and 690 are consistent with their neighbours (680 and 695). The filter dropped QQQ 705–715 and SPY 720/765/775, which are irrelevant to the trade.
- **Independent check from market prices** (not the models): digital odds from the call price slope.
  - P(SPY ≥ 750) ≈ (C745 − C755)/10 ≈ **7.9%**.
  - P(QQQ ≥ 690) ≈ (C685 − C695)/10 ≈ **13.3%**.
  - The market also favours QQQ, by ≈ +5.4 points. Both models overstate the absolute odds, but all three lenses agree on the direction. QQQ needs +2.0% in 4 days against SPY's +1.7%, with higher volatility, and the spread pays 5× against 4.4×.

**Execution (rule 2a: close, confirm, open from proceeds):**
1. **Closed 120 × SPY 740/750:** filled **$2.15 credit** at 15:19:41 UTC (740C sold at 2.42, 750C bought at 0.27), so **+$25,800**.
   - The mleg order rested at $2.28, $2.26 and $2.21 while SPY slipped; I re-quoted before each change and it filled at a $2.10 limit.
   - Sleeve cash = $25,800 + $1,160 = **$26,960**. No orphan legs.
2. **Opened QQQ 685/690:** the mleg order would **not fill** even at $1.03 to $1.08, which was 10–20% through a natural price of $0.88–0.93.
   - I re-quoted each time and the quotes were sane, so this was a paper-engine mleg issue (same as the 16 Dec IWM order), not a bad quote.
   - Cancelled it and **legged in, long first:** bought **235 × QQQ 261231 685C at $1.26** (15:24:2x UTC), then sold **235 × 690C at $0.48** (15:24:5x UTC).
   - **Net debit $0.78** × 235 = **$18,330**.

**New position:** long 235 × QQQ 31-Dec-26 685/690 call spreads + ≈ **$8,618** sleeve cash.
- **If QQQ ≥ 690 at expiry, the sleeve = 235 × $500 + $8,618 = $126,118 ≥ $120k ✔.**
- If QQQ ≤ 685, the sleeve keeps **$8,618**, a much bigger loss floor than the old $1,160.
- Odds of QQQ ≥ 690 from 676.75: lognormal 19.6% / 23.2% / 26.1% (18 / 21 / 24% volatility); market-implied ≈ 13%.
- Account equity is $76,687; the rest of the account is untouched (cash outside the sleeve ≈ $49,962).
- About $12 of regulatory fees.

**Rule updates (STRATEGY.md):**
- Rule 1 take-profit: the spread at **$4.61 or more** (sleeve ≥ $117k).
- Rule 2a: added the **legging fallback** (long leg first, then the short leg straight away, sized for the worst-case debit).

**Triggers for 29–31 Dec:**
- Take profit at a spread of $4.61 or more (QQQ ≈ 690 with little time value left).
- On 31 Dec, if QQQ is between 685 and 690 at the check, close before the bell.
- The rotation test now compares other structures against **QQQ 685/690** as the holding.

## 2026-12-29 — Pre-market prep (9:40 pm SGT / 8:40 am US Eastern)

**Account:** PA3U4098Z (paper) confirmed. Positions match: long 235 × QQQ 685C (avg $1.26), short 235 × 690C (avg $0.48), net $0.78. No open orders.
- Sleeve cash ≈ $8,606 (account cash $58,578.88 minus the untouched ≈ $49,973 reserve; about $25 of fees in total).

**28 Dec close:** SPY 738.58 (−0.2%); **QQQ 678.67** (−0.3%); IWM 267.21. The market recovered most of the Cuba and chip-curb gap during the session.
- Spread marks at the close: $1.15 / $0.68 → **$0.47**.
  - Alpaca's position marks are noisy; the account equity of $73,854 embeds these marks.
- QQQ is trading 677.1 pre-market (−0.2%). Futures are subdued: Cuba strikes and AI chip curbs are still weighing.
- Pre-market option quotes are wide: 685C 1.09 / 1.44, 690C 0.37 / 0.47. Natural ≈ $0.62, mid ≈ $0.85. **Sleeve ≈ $23.2–28.5k.**
- **3 trading days left** (29, 30 and 31 Dec). No tier-1 US data today.

**Odds of QQQ ≥ 690 by 31 Dec:**
| QQQ | 18% vol | 21% vol | 24% vol |
|---|---|---|---|
| 678.67 (Monday close; needs +1.7%) | 20.0% | 23.5% | 26.4% |
| 677.1 (pre-market; needs +1.9%) | 16.8% | 20.5% | 23.6% |

Market-implied, (C685 − C695)/10 on wide pre-market quotes: ≈ 10%. Re-check on live quotes at the check.

### Today's plan (for the 11:15 pm SGT check)
- Confirm the `PA` account; save QQQ as the holding snapshot (`cur` 685/690 × 235, cash ≈ 8,606), with SPY and IWM as alternatives; run `rotation_check.py` (QQQ file first).
- **Hold by default.** The 5-point rule applies.
  - Switching costs about 2–4 cents per spread on 235 spreads plus the slippage seen yesterday, so a borderline signal should be re-checked on fresh quotes, as yesterday.
- **Triggers:**
  - QQQ ≥ 688: the spread is worth about $3+; watch take-profit at a spread of **$4.61 or more** (sleeve ≥ $117k).
  - QQQ ≤ 670: the spread is nearly worthless (< $0.15); re-run rotation rule 2d carefully if hold's odds drop below 5%.
- **31 Dec window:** the 11:15 pm SGT check (10:15 am US Eastern) is the last chance before the bell. If QQQ is between 685 and 690 then, close; if it's above 690 with the spread near max, take profit.

## 2026-12-29 — Main check (11:15 pm SGT / 10:15 am US Eastern): hold QQQ 685/690

**Account:** PA3U4098Z (paper) confirmed. Positions match: long 235 × 685C, short 235 × 690C. No open orders.

**Snapshot (15:15 UTC):** **QQQ 678.35** (−0.05%); SPY 737.4 (−0.2%); IWM 266.9.
- 685C 1.27 / 1.28, 690C 0.41 / 0.42. The spread exits at **$0.85** at the natural price.
- Sleeve ≈ **$28.6k** (account equity $77,849). 3 trading days left, including today.

**Rotation test** (`2026-12-29_1515Z*`, QQQ as the holding): fair ceiling 23.8%.
- **Hold QQQ 685/690:** bootstrap **24.2%**, lognormal-18% **30.8%**, lognormal-21% **33.3%**.
- The best alternative is the holding itself. SPY 740/750 scores 15.0% / 19.5% (−9 / −11 points); IWM 270/275 scores 8.8% / 13.3%.
- **Decision: HOLD.** Nothing placed.

**Market-implied odds:** P(QQQ ≥ 690) ≈ (C685 − C695)/10 ≈ **11.0%**; P(SPY ≥ 750) ≈ (C745 − C755)/10 ≈ **3.3%**.

**Rotation so far:** had we kept SPY 740/750 × 120, the sleeve would be ≈ 120 × (1.73 − 0.07) × 100 + 1,160 ≈ $21.1k. That's **≈ +$7.5k** from the 28 Dec switch, and the market-implied odds are 3× better (11% against 3.3%).

**Plan for 30–31 Dec:**
- Take profit at a spread of $4.61 or more (QQQ ≳ 689–690 with little time value left).
- **31 Dec, 10:15 am US Eastern** (last check before the bell):
  - If QQQ is between 685 and 690, close (rule 1 / 31-Dec rule).
  - If QQQ is ≥ 690 and the spread is ≥ $4.61, take profit.
  - If QQQ is well below 685, the spreads expire worthless (no action needed; the sleeve keeps ≈ $8.6k).
- **Expiry risk:** Alpaca auto-handles in-the-money options at expiry. Closing at the check removes pin risk around 685 and 690.

## 2026-12-30 — Pre-market prep (9:40 pm SGT / 8:40 am US Eastern)

**Account:** PA3U4098Z (paper) confirmed. Positions match: long 235 × QQQ 685C, short 235 × 690C (31 Dec). No open orders.

**29 Dec close:** **QQQ 674.72** (−0.6%; Nvidia and chip stocks dragged); SPY 736.27 (−0.3%); IWM 266.58.
- Account equity at the close was $65,159, so the spread was marked at ≈ $0.28 (685C 0.41, 690C 0.13).

**Today:** QQQ is trading **678.2 pre-market (+0.5%)**. Futures are mixed; **FOMC minutes at 2 pm US Eastern** (3 am SGT, after our check).
- Pre-market quotes are wide: 685C 0.56 / 0.77, 690C 0.23 / 0.25. Natural ≈ **$0.31**, mid ≈ $0.42. **Sleeve ≈ $15.9–18.5k.**
- **2 trading days left** (30 and 31 Dec).

**Odds of QQQ ≥ 690 by 31 Dec:**
| QQQ | 18% vol | 21% vol | 24% vol |
|---|---|---|---|
| 674.72 (close; needs +2.3%) | 8.1% | 11.6% | 14.7% |
| 678.2 (pre-market; needs +1.7%) | 14.0% | 17.8% | 20.9% |

Market-implied odds need live quotes; check them at 11:15 pm SGT.

### Today's plan (for the 11:15 pm SGT check)
- Confirm the `PA` account; save QQQ (holding) / SPY / IWM snapshots; run `rotation_check.py` (QQQ file first).
  - Check rule 2d: if hold's lognormal-18% odds fall below 5%, switch if an alternative is ≥ 2× hold's odds and ≥ +1 point on both models.
- **Hold by default.**
- **Triggers:**
  - QQQ ≥ 686: the spread is worth about $2+. Take profit only at a spread of **$4.61 or more** (unlikely before 31 Dec, given time value).
  - QQQ ≤ 672: the spread is worth < $0.15; check rule 2d. A switch would be sized from ≈ $10–12k.
- **Tomorrow (31 Dec), 10:15 am US Eastern:** the last check before the bell.
  - If QQQ is between 685 and 690, close.
  - If QQQ is ≥ 690 with the spread ≥ $4.61, take profit.
  - If QQQ is ≥ 690 but the spread is still below $4.61 (time value), close anyway if it's ≥ ≈ $4.40, because the sleeve would be ≥ $112k. Otherwise hold to the bell only if QQQ is comfortably above 690 (≥ 692), accepting auto-exercise handling.
- **Phase 2 setup** follows on 1–4 Jan (STRATEGY.md "Phase 2 operating plan": Case A or B).

## 2026-12-30 — Main check (11:15 pm SGT / 10:15 am US Eastern): hold QQQ 685/690

**Account:** PA3U4098Z (paper) confirmed. Positions match: long 235 × 685C, short 235 × 690C. No open orders.

**Snapshot (15:15 UTC):** **QQQ 676.43** (+0.3% today, but it gave back most of the 678 pre-market gain); SPY 736.3; IWM 265.1 (−0.6%).
- 685C 0.30 / 0.31, 690C 0.12 / 0.13. The spread exits at **$0.17** at the natural price.
- Sleeve ≈ **$12.6k** (account equity $64,219). 2 sessions left, including today's.

**Rotation test** (`2026-12-30_1515Z*`): fair ceiling 10.5%.
- **Hold QQQ 685/690:** bootstrap **13.7%**, lognormal-18% **23.6%**, lognormal-21% 26.9%.
  - The models use 2 full days; there are really ≈ 1.8 days left, and they overstate the odds.
- The best alternative is the holding itself; SPY 740/750 scores 9.0% / 12.5%.
- Hold's lognormal-18% odds are above 5%, so rule 2d doesn't apply.
- **Market-implied:** P(QQQ ≥ 690) ≈ (C685 − C695)/10 ≈ **2.9%**; P(SPY ≥ 750) ≈ 1.4%.

**Decision: HOLD.** QQQ needs +2.0% by tomorrow's close (a ≈ 1.5–2σ move).
- Closing now would lock in ≈ $12.6k but gives up the only remaining path to the target.
- Holding risks ≈ $4.0k of spread value; the $8.6k of sleeve cash is safe either way.
- The mandate is to uphold the $120k target, so the asymmetry (risk $4k for a ≈ 3% shot at $126k) favours holding.

**31 Dec plan (10:15 am US Eastern check, the last before the bell):**
| QQQ at the check | Action |
|---|---|
| ≥ 690 with the spread ≥ $4.61 | Take profit |
| ≥ 690 with the spread $4.40–4.61 | Close (sleeve ≥ $112k; avoids pin risk) |
| 685–690 | Close at whatever the spread is worth (in the money but below max) |
| < 685 | Let it expire. Closing for a few cents isn't worth it; the long 685C expires worthless with the short |

- Then set up Phase 2 (Case B likely): record the opening sleeve and switch both check-ins to weekly.

## 2026-12-31 — Pre-market prep (9:40 pm SGT / 8:40 am US Eastern): Phase 1 expiry day

**Account:** PA3U4098Z (paper) confirmed. Positions match: long 235 × QQQ 685C, short 235 × 690C (expire today). No open orders.

**30 Dec close:** **QQQ 669.63** (−0.75%); SPY 729.61 (−0.9%); IWM 262.45 (−1.6%). AI jitters dragged the market before the FOMC minutes.
- QQQ is **666.1 pre-market (−0.5%)**.
- Option quotes: 685C 0.03 / 0.05, 690C 0.03 / 0.04, so the spread is worth ≈ $0.00–0.02.
- Account equity is $58,109.

**Odds:** QQQ needs **+3.6% today** (from 666.1) to reach 690, a ≈ 3σ+ move for one day. Lognormal odds are ≈ 0.1–1% (18–24% volatility); market-implied odds are effectively zero.
- **Phase 1 will almost certainly miss the $120k target.**

**Expected settlement:** both legs expire out of the money, so the sleeve is the **≈ $8,606** of cash.
- Sleeve result: $50,000 → ≈ $8.6k (**−83%**).
- Account: $100,000 → ≈ $58.6k (−41.4%).

### Today's plan (11:15 pm SGT / 10:15 am US Eastern, the last check before the bell)
- Confirm the `PA` account and positions; save snapshots; run the rotation test for the record.
  - Any 31 Dec alternative needs a same-day move just as extreme, so no rotation makes sense.
- **If QQQ < 685 (expected):** let both legs expire worthless. There's no assignment risk with the short 690C at least $5 out of the money. Closing for about a cent each isn't worth the fees and fill hassle.
- **If QQQ rallies to 685 or above (very unlikely):** close at the check per the 31-Dec rule; take profit if the spread is ≥ $4.61.
- **After the check:** record the Phase 1 result and start Phase 2 per STRATEGY.md ("Phase 2 operating plan", **Case B: missed**).
  - Opening sleeve ≈ $8.6k. Stage 1 target: $120k by 31 Dec 2027.
  - Move both check-ins to weekly from the first week of January.

## 2026-12-31 — Phase 1 post-mortem and Phase 2 rule changes (asked for by the user)

The user asked what went wrong in Phase 1 and what can be improved, then said "make it happen". The full post-mortem is in `STRATEGY.md` ("Phase 1 post-mortem").

**Causes:**
1. One concentrated bet on day one (750/770: −$47k).
2. Holding a decaying position under a test built only to compare alternatives.
3. Models ≈ 5× too optimistic on short-dated odds.
4. No banking of the 24 Dec recovery ($41k sleeve).
5. Execution and data mistakes, and only one trading check a day.

**Changes made now:**
- **Code:** `sim/rotation_check.py` prints market-implied odds ("mkt") for the holding and every alternative.
  - ROTATE now also needs market-implied ≥ +3 points (rule 2f).
  - It accepts a `"goal"` key, so attempts are sized to Phase 2 milestones.
  - Back-tested on 28 Dec: still ROTATE (market-implied 7.8% → 13.3%). On 30 Dec: hold, with market-implied 2.9%.
- **STRATEGY.md:**
  - New Phase 2 rules: 2f (market-implied odds lead), 6 (tranches, ≤ ⅔ staked, 30–90-day expiries), 7 (early exit or roll at −50% with > 50% of time left), 8 (bank ⅓ of the gain at each milestone or doubling) and 9 (extra pre-close check in expiry weeks).
  - Case B milestone ladder: $8.6k → $30k → $120k by end-2027.
  - Honest odds stated: ≈ 0.3% fair ceiling for NZD 5M from $8.6k.
- **Next:** tonight's expiry check settles Phase 1. Phase 2 setup follows: weekly check-ins, pre-close checks in expiry weeks, and the first Case B attempt in the first week of January.

## 2026-12-31 — Main check (11:15 pm SGT / 10:15 am US Eastern): Phase 1 closed, target missed

**Account:** PA3U4098Z (paper) confirmed. QQQ **665.5** (−0.6%), SPY 726.4, IWM 260.3. QQQ needed +3.7% by the close, so the spreads were worthless (685C quoted 0.07/0.08 but sitting above the 675C 0.03/0.04 and 680C 0.04/0.05, a bad quote per rule 2e; 690C 0.00/0.01).

**What I did (salvage, not a strategy trade):**
- Two-leg close at a $0.03 credit rested for 2 minutes with the natural at $0.06 (the paper engine again). Cancelled.
- Legged out in the safe order: **bought back the short 690C × 235 at $0.01** (−$235, filled at once), so nothing is left short.
- **Sell 685C × 235** at $0.06, then re-priced to $0.02 after the re-quote; still resting at the check. It's a long call with no risk; if it fills, +$470, otherwise it expires worthless tonight.
- No rotation: any 31 Dec alternative would need an equally extreme same-day move.

**Phase 1 final result:**
| | Start | End | Change |
|---|---|---|---|
| $50k sleeve | $50,000 | **≈ $8,371** (+$470 if the 685C sells) | **−83%** |
| Whole account | $100,000 | **$58,338** cash (+$470) | −41.7% |
| Reserve outside the sleeve | $50,000 | ≈ $49,967 | fees only |

**Phase 2 starts now (Case B, rules 2f and 6–9 in STRATEGY.md).** Opening sleeve ≈ $8.4k. Milestones: M1 $30k, M2 $120k by 31 Dec 2027.
- Both check-ins moved to **weekly on Mondays** (9:40 pm pre-market, 11:15 pm main check, SGT). First: **Mon 4 Jan 2027**, which places the first tranche: ≤ ⅔ of the sleeve in a 30–90-day call spread sized to M1, market-implied odds ≥ 20%.
