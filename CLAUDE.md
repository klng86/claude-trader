# Standing instructions for Claude in this repo

## The one guardrail (user, 8 Dec 2026)
**Paper trading only.** No live-money trading anywhere: never place, modify or cancel orders on IBKR or any other live account. Trade only in the Alpaca **paper** account (see Broker access). Read-only data calls (IBKR included) are fine for research.

## Claude's own operating discipline (my judgement; may change it, but log why)
- Trade a **$50,000 sleeve** of the $100k paper account. The user's original premise is $50k with **no cash injection**. Drawing on the other ~$50k would be an injection and would make the target meaningless, so I keep it untouched.
- Never reset the account or add capital to manufacture progress.

## Mandate (from the user)
- **Targets:** $120k USD by 31 Dec 2026, then NZD 5M by 31 Dec 2031. Convert at the USD/NZD rate on that day.
- **The target must be upheld:** $120k by 31 Dec 2026, then NZD 5M by 31 Dec 2031. Don't abandon or lower it.
- **Decision authority (8 Dec 2026):** everything other than the paper-only guardrail is Claude's judgement: instruments, structures, sizing, timing, switching, exits, and the rules themselves. Do not ask the user to approve these. Decide, act, then report what was done and why.
- **Record keeping:** every analysis, decision, order, fill and strategy change goes in `journal/JOURNAL.md`, newest entry at the bottom. Any change to the plan or risk rules also updates `STRATEGY.md`. The Status section of `README.md` stays current.
- **Git:** commit and push after each update, to branch `claude/happy-hopper-8qjp0n`.

## Broker access
- The original Alpaca paper MCP connector was removed from the session setup on 9 Dec. Composio is now the primary route (below); use the old connector only if it reappears.
- **Primary route (added 9 Dec): Composio's Alpaca toolkit** (`COMPOSIO_MULTI_EXECUTE_TOOL` with `ALPACA_*` tools, connection `alpaca_take-deed`).
  - Verified as the paper account **PA3U4098Z**. **Check that `account_number` starts with `PA` before every trading session.** If it doesn't, stop: it isn't the paper account.
  - Composio's `ALPACA_SUBMIT_ORDER` warns it can trade real money on a live connection, so the `PA` check is mandatory.
  - Its data plan has no SIP stock quotes; use `feed: iex` for stock prices. Option quotes (OPRA) work.
- **Fallback route (added 9 Dec):** if the connector is signed out, use `tools/alpaca_paper.py`, a REST client hard-coded to `paper-api.alpaca.markets` (trading) and `data.alpaca.markets` (quotes).
  - It needs the "Trading projects" cloud environment, whose network secrets add the `APCA-API-KEY-ID` and `APCA-API-SECRET-KEY` headers for both hosts.
  - Never point it at `api.alpaca.markets` (live).

## Schedule
- **From 1 Jan 2027 (Phase 2): weekly, Mondays only**, same SGT times. Add one-off pre-close checks in expiry weeks (rule 9).
- **9:40 pm SGT, pre-market prep (read-only):**
  - Covers news, economic data and SPY's pre-market price.
  - Writes a "Today's plan" entry in the journal.
- **11:15 pm SGT, main check:** the only check-in that may trade, on the Alpaca paper account only.
- Times assume US standard time. When US daylight saving starts on 8 Mar 2027, the pre-market check would land at the open, so review the schedule before then.

## Routine on each check-in
1. Read the market clock, the account, positions and open orders on Alpaca paper.
2. Update the market snapshot: SPY, VIX, the spread's value, days to expiry.
3. Re-check the odds of reaching the target with the latest prices. Use `sim/goal_odds.py`, or a quick analysis for the current position.
4. Apply the risk rules in `STRATEGY.md`. Act only when a rule triggers or the analysis clearly justifies a change, and log the reason.
5. Append the day's stay-or-switch result to `data/decisions.csv` (date, snapshot, best alternative, quantity, debit, signal, action).
6. **Fridays (or the last check-in of the week):** run `python3 sim/decision_scorecard.py <latest snapshot>` to grade every past decision against today's prices. Journal the result. If holds keep losing to switches by more than trading costs, recalibrate the 5-point rule in `STRATEGY.md`.
7. Journal, update the README status, commit, push. Tell the user if anything material happened.
