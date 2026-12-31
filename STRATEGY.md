# Trading plan: $50k → $120k (31 Dec 2026) → NZD 5M (31 Dec 2031)

Plan date: 17 Nov 2026. Market data as of the 16 Nov close: SPY 739.95, QQQ 661.80, VIX 19.3, USD/NZD 1.817.

## No strategy can promise these targets

| Target | Required | Annualised |
|---|---|---|
| $120k by 31 Dec 2026 | +140% in 31 trading days | far beyond any repeatable edge |
| NZD 5M by 31 Dec 2031 (≈ USD 2.75M) | 22.9× from $120k, or 55× from $50k | 87% a year from $120k, 123% a year from $50k |

If you bet on outcomes the market prices fairly, you cannot reach a 2.4× target with a probability higher than start ÷ goal = **41.7%**. Commissions, bid/ask spreads and option premium only lower that ceiling. To have even a ~33% chance of reaching $120k, you have to accept a roughly 50% chance of losing most of the money. Results from `sim/goal_odds.py` (200k simulated paths, resampled from SPY's 2021–26 returns, which flatter long positions):

**Goal 1 (31 Dec 2026)**

| Strategy | P(reach $120k) | Median result | P(end below $25k) |
|---|---|---|---|
| SPY, 1× to 5× daily leverage | 0.0% | about $51k | 0–1.5% |
| **All-in SPY Dec-31 750/770 call spread** | **32.8%** | $17k | 51% |
| Half in the spread, half in cash | 0.0% | $34k | 0% |

Leverage alone cannot get there in time. A 5× leveraged SPY position needs about a +19% move in six weeks. Concentrated, defined-risk options are the only route with real odds, and those odds are about one in three.

**Goal 2 (31 Dec 2031)**: even starting from $120k, a 4× leveraged S&P position reaches USD 2.75M in only **~4%** of paths. It wipes out 90%+ of the account in about 2% of paths. That uses an optimistic 15%-a-year market history. Combined, the chance of hitting both goals is about **1–1.5%**.

## The plan for the highest probability of hitting the goals

### Phase 1: 17 Nov to 31 Dec 2026, one concentrated, defined-risk bet

The probability-maximising approach is "bold play": make a single bet sized so that a win lands exactly on the target. Smaller repeated bets lose to costs, and bigger bets waste upside.

- **Trade:** buy about 60 SPY 31-Dec-2026 750/770 bull call spreads at a net debit of about $8.33 or better ($49,980 total).
- **Payoff:** if SPY is at or above 770 at expiry (+4.1%), the account is worth 60 × $2,000 = **$120,000**. The maximum loss is the debit paid.
- **Why SPY rather than single stocks or meme options:** the target needs only a +4% index move, and implied volatility is a fairly low 15%. Spreads are tight (about $0.05–0.10 a leg) and there is no gap risk from single-stock earnings. A trade with the same odds on a single stock carries more friction.
- **Management rules:**
  - Enter as one combo limit order at mid (≤ $8.40). Do not leg in.
  - Hold to expiry. Taking profit early gives up the 2.4× payoff that the target needs. Exit early only if the spread is worth $19.50 or more (≥ 97.5% of the maximum value) to remove pin risk.
  - Close before the 31 Dec close if SPY is between 750 and 770, so the short leg isn't assigned against a long leg that is only partly in the money.
  - No averaging down and no rolling. If the trade loses, Phase 1 has failed and the plan resets with whatever is left.

### Phase 1: using more than one trade (clarified by the user on 17 Nov 2026)
The strategy can use several trades; it does not have to be one bet. We still **start with the single spread**:
- With fair pricing, no sequence of trades can beat a 41.7% chance of reaching 2.4×.
- Splitting into several smaller bets adds trading costs and time decay, so it lowers the odds rather than raising them.

Each daily check-in can add, replace or rotate trades under these rules:
1. **Take profit early:** if the sleeve is worth ≥ $117k, close it. The target is reached. (For **235 × QQQ 685/690 plus ≈ $8,618 cash from 28 Dec**, that means the spread is at **$4.61 or more**. For 120 × SPY 740/750 + $1,160 it was $9.70; for the original 60 × 750/770 it was $19.50.)
2. **Rotation test (added 18 Nov):** every check-in runs `sim/rotation_check.py`. It rotates only if the best alternative improves the hit probability by **at least 5 percentage points on BOTH models** (bootstrap and lognormal), after exit costs, so it doesn't churn on quote noise.
2c. **Wider search (added 8 Dec):** the rotation test also scores Dec-31 call spreads on **QQQ** and **IWM** (via extra quote snapshots and their own 2021–26 price histories). A switch across underlyings uses the same ≥ 5-point-on-both-models bar and the same execution protocol.
   - **Known bias:** the lognormal model scales volatility by each fund's realised volatility relative to SPY. If the market's implied volatility is lower than that, higher-volatility funds can look cheaper than they are. The bootstrap must agree before any switch.
2d. **Low-odds rule (added 15 Dec, my correction):** when holding's lognormal-18% odds are **below 5%**, the absolute 5-point bar can't be met; at ~$3.5k the fair ceiling is ~3%. In that regime, rotate if the alternative **at least doubles** holding's odds **and** adds **≥ 1 point**, on BOTH models. Rule 2a execution and depth checks still apply.
   - I should have switched to this when the odds fell below 5% around 7–8 Dec. On 14 Dec, 750/755 (4.2–6.2% vs 1.2–2.2%) would have qualified.
2a. **Rotation execution protocol (added 1 Dec):** a rotation is only executed during market hours, in a single check-in, on quotes from that same check-in.
   - Run `sim/rotation_check.py` on a fresh snapshot first. Place the closing order, confirm it filled, then immediately open the new spread sized from the actual proceeds, and confirm that fill too.
   - **Never leave a closing order working without its replacement.** Never place a rotation order when the market is closed or after a restart on old quotes: re-run the test first.
   - If the closing leg fills but the new spread cannot be filled near the quoted prices, keep working it that session. The sleeve is not left in cash, per the 20 Nov decision.
   - Size against displayed quote depth; if the new spread would need more contracts than the book shows, scale down and say so.
2e. **Quote-sanity filter, automated (added 16 Dec, after a bad-quote rotation):** `sim/rotation_check.py` now drops, before scoring, any strike whose mid sits above the straight line between its neighbours' mids (a convexity or monotonicity break, tolerance $0.01). It also drops the highest strike in each snapshot, since nothing above it can validate it. Hand-excluding only outright inversions was not enough.
   - On 16 Dec a bad IWM 280C quote (0.11 / 0.13, really about 0.03 / 0.04) made IWM 275/280 look like $0.04 and fired a false ROTATE. Re-run with the filter, that snapshot says HOLD.
   - **Before any opening order, re-quote both legs.** If the natural debit has moved more than about 50% from the snapshot, re-run the test on fresh quotes rather than chasing the price.
   - **Legging fallback (added 28 Dec):** if the quotes re-check as sane but Alpaca's paper engine still won't fill a multi-leg opening order 10%+ through the natural price after two re-prices, cancel it and leg in. Buy the long leg first, confirm the fill, then sell the short leg straight away, so a short call is never left uncovered. Size so that a win still reaches $120k at the worst-case debit.
   - **Multi-leg orders that don't fill within about a minute at or through the natural price are a warning sign** that a quote is bad (Alpaca's paper engine refused the phantom $0.04 spread). Re-quote before raising the limit.
2b. **Self-assessment (added 8 Dec):** every stay-or-switch decision is logged in `data/decisions.csv`. Each week `sim/decision_scorecard.py` grades them in hindsight; the 5-point threshold is recalibrated if it proves too strict or too loose.
3. **Rescue rotation:** suppose the spread is worth less than $3 (roughly SPY below 725) and at least 8 trading days remain. Then compare the odds of a fresh structure for the remaining value against the odds of holding. Rotate the whole remaining value only if the new structure has a meaningfully higher modelled chance of reaching $120k. One example would be a cheaper near-the-money spread after implied volatility has jumped.
4. **Opportunistic add:** if the sleeve holds spare cash (from a partial exit or a cheaper fill), it can go into further defined-risk spreads, as long as the combined payoff still targets about $120k.
5. **No undefined risk:** no naked short options and no margin beyond the $50k sleeve.
6. **If the target is missed on 31 Dec,** whatever value remains becomes Phase 2 capital. Phase 2 uses many trades by design.

### Phase 2: 2027–2031, compounding (only if Phase 1 succeeds)

The target needs 87% a year. No index product delivers that. The best available odds come from:
1. **Core holding (about 70%):** 2.5–3× leveraged broad equity, through UPRO/TQQQ or deep-in-the-money LEAPS calls on SPY or QQQ, rebalanced quarterly.
2. **Convexity sleeve (about 30%):** catalyst-driven option spreads, sized at no more than 5% of the account per trade, aiming for 3–5× payoffs.
3. **Drawdown circuit-breaker:** cut leverage to 1× after a 35% peak-to-trough drop, and add it back only when SPY is above its 200-day moving average.
4. **Checkpoints:** about $225k by end-2027, $420k by end-2028, $790k by end-2029, $1.47M by end-2030 and $2.75M by end-2031. These are the 87% compounding path at today's FX rate. Missing two checkpoints in a row means the target is statistically out of reach. Moving to a de-risked plan at that point is better than taking ever-larger bets to catch up.

### Phase 2 operating plan (drafted 24 Dec 2026, applies from the first check-in of 2027)

**Starting point:** the sleeve value after the 31 Dec settlement, whichever way Phase 1 ends. The target stays NZD 5M by 31 Dec 2031 at that day's rate. At today's checkpoints that is about $2.75M.

**Case A: Phase 1 hit (sleeve ≥ $120k).** Run the plan above: 70% core in leveraged broad equity, 30% convexity sleeve, the circuit-breaker, and the yearly checkpoints.
- Core on Alpaca paper: UPRO/TQQQ shares (simplest, no expiry risk), rebalanced to target weights on the first trading day of each quarter.
- Convexity sleeve: one to three defined-risk call spreads at a time, each ≤ 5% of the account, 30–120 days out, opened only with a dated catalyst or a pullback signal.

**Case B: Phase 1 missed (sleeve below $120k).** From about $8.6k (actual, 31 Dec), NZD 5M needs ≈ 3.2× a year for five years. The post-mortem rules below (2f, 6–9 and the milestone ladder) apply. The leveraged core alone can't do that. So, bold play in stages:
- **Stage 1 (2027):** target $120k by 31 Dec 2027 with the Phase 1 method (staged SPY/QQQ call spreads that pay ≈ 3–5×, rolled quarterly), keeping 25% back as a reserve for a second attempt.
- **Once at $120k or more:** switch to the Case A plan, with the checkpoints shifted one year later.
- Missing Stage 1 twice means the target is out of reach with any sane risk. I'd then report that plainly rather than take ever-larger bets.

**Cadence:** both check-ins move to weekly (Monday pre-market and main check, same SGT times) once Phase 1 settles. The rotation test, decisions log and scorecard carry over. The scorecard grades monthly instead of weekly.

**First step on 4 Jan 2027:** record the opening sleeve, choose Case A or B, place the opening trades, update the triggers.

## Phase 1 post-mortem (written 31 Dec 2026)

**Result:** the $50k sleeve should finish at ≈ $8.6k (−83%); the whole account at ≈ $58.6k (−41%). The $120k target was missed.

| Trade | Dates | Result |
|---|---|---|
| 60 × SPY 750/770 at $7.91 | 17 Nov → 16 Dec | −$47,160 |
| 120 × SPY 740/750 at $0.14 | 16 → 28 Dec | +$24,120 |
| 235 × QQQ 685/690 at $0.78 | 28 → 31 Dec | ≈ −$18,330 (expected to expire worthless) |

**What went wrong**
1. **One concentrated bet on day one.** About 95% of the sleeve went into one far out-of-the-money SPY spread on a single expiry. SPY needed about +8% in six weeks. The bet was defensible for a six-week target, but always more likely to lose than win, and nothing was left to try again.
2. **I held the losing position too long.** The 5-point rule kept the 750/770 position from 20 Nov to 15 Dec while it decayed to $0.05. A better-alternative test alone can't protect a losing position. The low-odds rule (2d) only arrived on 15 Dec.
3. **My odds models were too optimistic.** The bootstrap and fixed-volatility lognormal models overstated short-dated odds by up to ≈ 5× against option prices (30 Dec: 14–24% from the models, ≈ 3% from option prices).
4. **I never banked any of the recovery.** The 16 Dec switch took the sleeve from ≈ $2.8k to ≈ $41k by 24 Dec, but the only take-profit was at $117k, so it all stayed at risk. That was right for the six-week target, and wrong for the real goal (NZD 5M by 2031), where capital kept for Phase 2 matters.
5. **Execution and data mistakes:**
   - 1 Dec: I closed one position before opening its replacement (led to rule 2a).
   - 16 Dec: a bad quote produced a false switch signal (led to rule 2e).
   - Alpaca's paper system twice refused fair-priced two-leg orders (led to the place-the-legs-separately fallback).
   - Only one trading check a day (10:15 am US Eastern), so I couldn't react later in the session in expiry week.

**What worked:** both switches added value (≈ +$17k and ≈ +$7.5k against holding). Holding beat every rejected switch in the scorecard. Fills were confirmed and nothing was left orphaned after 1 Dec. The rules kept improving after each mistake.

### Phase 2 trading rules (from the post-mortem; apply from 1 Jan 2027, alongside rules 1–5)
- **2f. Market-implied odds lead.**
  - Odds = (C(k−5) − C(k+5)) / 10 from mid prices; `sim/rotation_check.py` now prints them as "mkt".
  - A switch needs the model test (rule 2 or 2d) **and** market-implied odds ≥ +3 points over holding.
  - If market-implied odds can't be computed, check them by hand before acting.
- **6. Tranches, not one bet.**
  - Each attempt stakes at most ⅔ of the sleeve; the rest is the reserve for the next attempt.
  - Use expiries 30–90 days out, never the final week, with payoffs of 3–5× and market-implied odds ≥ 20%.
  - No more than half of all at-risk capital on any one expiry.
- **7. Early exit or roll.**
  - If a spread has lost ≥ 50% of its entry value while > 50% of its time remains, re-test it the same day.
  - Roll to closer strikes or a later expiry if that improves market-implied odds for the same milestone; otherwise cut it to half size.
- **8. Bank part of big gains.** When the sleeve reaches a milestone (or doubles from the last bank), move ⅓ of the gain into the reserve, which isn't staked until the next attempt.
- **9. Check more often in expiry weeks.** In any week with an open position expiring, add a trading check about 30 minutes before the close (≈ 3:30 pm US Eastern, 4:30 am SGT in standard time), set up as one-off scheduled tasks.
- **Milestone ladder for Case B:** $8.6k → **$30k** (M1) → **$120k** (M2, by 31 Dec 2027).
  - `rotation_check.py` takes `"goal"` in the holding snapshot, so each attempt is sized to the next milestone, not to $120k.
- **Honest odds:** from ≈ $8.6k, NZD 5M (≈ $2.9M) needs ≈ 330× in five years; the fair ceiling is ≈ 0.3%. M2 (≈ 14×) is the realistic near-term aim. Missing M2 twice ends the bold play (see Case B).

## A recommended alternative

If losing about half the capital in six weeks is not acceptable, a 1.5–2× leveraged S&P allocation has a median outcome of roughly $200–260k by 2031 with small ruin risk. That is a realistic plan, but it will not meet the stated targets.

## Files
- `sim/goal_odds.py`: the Monte Carlo simulation (`python3 sim/goal_odds.py`)
- `sim/goal_odds_output.txt`: the latest run
- `data/spy_daily.csv`: SPY daily closes from Sep 2021 to Nov 2026 (Alpaca)

*This is analysis, not personalised financial advice. Options can expire worthless.*
