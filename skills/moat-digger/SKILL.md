---
name: moat-digger
description: Moat Digger. Kill weak ideas fast with a 30-minute kill screen before anything is built ("should I build this", "kill this idea", "new idea"), and assess a startup idea, product or SaaS business on four questions (is there demand worth defending, does each sale make money, can someone official stop it, will it survive AI and copycats) and write STARTUP-DESCRIPTION.md plus MOAT-ASSESSMENT.md. Built on the MicroConf framework "The Only SaaS Moats Left in 2026" (Rob Walling, Einar Vollset), merged with 7 Powers, NFX, a16z, the Mom Test and First Round's Levels of PMF. Gives a demand evidence level, an economics check, 11 threats including legal exposure, 11 moats and a 0-100 score. Use when the user says "moat digger", "moat check", "moat score", "assess X with the moat framework", "would this survive AI", "is this defensible", "what moats does it have", or wants an idea screened before building, pitching, selling or raising money. Also use when they ask to show or compare all assessed ideas ("moat table", "compare the ideas"): reports are saved in one registry.
---

# Moat Digger: is it worth defending, and can it be defended?

Version 2. Rubric: `references/rubric.md`. Where each idea comes from: `references/sources.md`.
Sample input and output: `examples/sample/` in the repository this skill came from.

The lesson behind version 2: in a real case, friendly validation was mistaken for
product-market fit, and a first paying customer did not mean good revenue. A moat score alone
would not have caught it. So demand and economics are gates that come before the moats.

**Purpose:** kill weak ideas before months of building go into them. Every month on an idea is
a month of other income not earned. So for a new idea, start with the kill screen (section 0);
the full assessment is only for ideas that survive it or that already run.

**Settings** (environment variables, read by the script):
- `MOAT_DIGGER_RATE`: the founder's own hourly rate in EUR, meaning what an hour of their time
  earns elsewhere (consulting, a job). Ask for it once. Without it the script uses EUR 100 as a
  placeholder and says so.
- `MOAT_DIGGER_REGISTRY`: the folder where all assessed ideas are stored. Default:
  `~/moat-digger/assessments`.

## 0. Kill screen (new ideas, before any code; about 30 minutes)
Answer in chat, from what the founder said plus a few quick searches; no code, no build.
1 - **Who decides and pays, and what do they pay today** for this problem (a named company or
    person, and the money or hours spent now)? Nobody named: KILL, or TEST FIRST.
2 - **Demand level now** (gate 1, rubric). Level 0 or 1: TEST FIRST with the cheapest test that
    can make a stranger commit money within 4 weeks (pre-sale, paid pilot, deposit, signed order).
    Interest, likes, waitlists and friends do not count.
3 - **AI and platform check.** Ask two or three chat assistants to do the core job today, and
    name the platform that already owns the customer. A chat assistant does 80% of it, or the
    platform could ship it in a sprint, and no barrier outside the code exists: KILL.
4 - **Moat route.** Name the one moat reachable in 12 months, its barrier, and the founder's
    unfair access to it (people, data, licence). None: KILL as a business (fine as a hobby or a
    showcase, said out loud).
5 - **Price of being wrong.** Hours planned until a first paying stranger, times the founder's
    hourly rate. Say the figure in money.
Verdict, one of three:
- **KILL**: say why in one line.
- **TEST FIRST**: one test, a date, an hour budget, and the pass condition written down before
  starting. If the date passes without the pass condition, the idea is killed: do not move the
  date.
- **DIG**: run the full assessment below.
Add one line per screened idea to `KILL-LOG.md` next to the registry folder (date, idea,
verdict, reason, test and date if any), so the pattern across ideas stays visible.

## 1. Facts first
- Collect the business facts with `references/data-gathering.md` before any scoring: the
  source order, the three states (CURRENT, PLANNED, IDEA) and the items, each tied to the gate,
  threat or moat it feeds. Real numbers beat documents: the payment provider, the database,
  analytics.
- If the project has no startup description, write `STARTUP-DESCRIPTION.md` in its root first.
- Every fact comes from a source opened in this session or is marked **unverified** or
  **hypothesis**. Look missing facts up yourself, then state any remaining assumption in the
  intake table.

## 2. Score (anchors in `references/rubric.md`)
1. **Intake table**: value proposition, who decides and pays, the customer's outlook with AI,
   pricing model, core workflow, top 3 features, upstream platforms, data stored, real-world
   actions, regulatory footprint, and the team's unfair access (to partners, regulators, data)
   that the Reachable moats depend on.
2. **Gate 1, demand evidence (0-5)**: what customers did, never what they said. Free pilots and
   friends' money stop at 2; one paying customer stops at 3.
3. **Gate 2, economics** (pass, watch, fail, fail (plan), unknown): gross margin after fees,
   payouts, AI and hosting costs; contribution per customer; LTV to CAC; payback; retention.
4. **11 threats** (0-2) with a one-line reason and evidence, including **V11 legal exposure**.
   Say what was not tested and name the cheapest test (V6: ask two chat assistants the
   customer's real question).
5. **11 moats** (0-10) in three columns, **Today** (exists now), **Reachable** (12-24 months),
   **Stretch** (everything goes right), each with confidence H, M or L. Apply the scoring
   rules: benefit and barrier, stage fit, no credit for a partner's licence, then a sceptic pass.
6. **Moat trend**: widening, stable or narrowing, with the reason.
7. **Dig plan, the headline.** The value is in digging the moats, so Reachable is the score
   that matters. For every Reachable change from Today (a moat up, a threat down) write one
   dig: route (concrete steps), when (P0, P1 after a payment, P2 with traction), hours, months
   to the first proof, `hours_basis` (why that many; mark it an estimate), `gate` ("first_sale"
   when it waits for a paying stranger), what must be true, first proof (the first visible
   milestone), confidence, source. A dig that is part of the move above gets 0 hours. Changes
   without a dig do not count: the script reports **Reachable backed** next to Reachable
   claimed and charts score against hours. Take the lower bound of any range. Say plainly when
   no dig reaches 7 on any moat: then no deep moat is reachable, only shallow ones.
8. **Money view.** Estimate the idea's revenue and compare it with the effort: when does it
   break even, if ever? Add a `revenue` block (format in the script header): prices from the
   idea's own description or quotes; sales per month, timing, delivery hours and churn are
   guesses and the `basis` says so. The script counts every future hour at the founder's hourly
   rate (income given up), not hours already spent, and gives the break-even month within 36
   months and the sales a month needed to break even by month 24. Report that last number: it
   is the honest test, because it does not depend on the sales guess.
9. **Compute with the script, never by hand.** Write `moat-scores.json` (format in the script
   header) and save it to the registry:
   `python3 scripts/moat_digger.py save <project>/moat-scores.json` (path relative to this
   skill's folder). Paste its two tables into the report. Use `score` instead of `save` for a
   dry run.

## 3. Recommend
- Fix the weakest gate first: demand, then economics, then legal, then moats. A strong moat
  plan for an idea nobody has paid for is the wrong next step; say so.
- "From, to" moves ranked P0 (survival, next 30 days, cheapest test first), P1 (fortification),
  P2 (compounding), each with concrete steps and the expected effect. Moves table in the rubric.
- Offense from the rubric: place the product on the ladder (dashboard, assistant, worker,
  compounding worker), ask the tenfold question, run the agent test (does an agent pick it
  without being told its name?), and name which old defences it still leans on.
- Kill-switch fired: say plainly that no feature saves it and propose 2 pivots to a surviving
  customer group.
- End with what it means for decisions: build, pilot cheaply, sell or licence to a platform,
  park, raise money or not.

## 4. Write up
- `MOAT-ASSESSMENT.md`: Verdict (about 5 numbered points, overall verdict from the script
  first), note on the framework, intake, gates (demand, economics), threats table, moats table
  (Today, Reachable, Stretch, confidence), script tables, moves, "What this means for
  decisions".
- Caveats every time:
  - the 10 attacks and 8 moats are from the talk by Rob Walling and Einar Vollset; the formula,
    weights and tiers come from a separate scoring specification; M9, M10, M11, V11, the gates
    and two caps are Moat Digger additions (sources in `references/sources.md`);
  - the formula is strict: zero threats, two moats at 8 and the rest at 3 scores only 44. Read
    the shape, not only the number;
  - where the framework does not fit the business, say so instead of forcing a score.
- Then a short chat report: Reachable backed (headline), Reachable claimed, Today, Stretch, the
  overall verdict, failed gates, the first dig and its first proof, one next step.

## 5. Registry and comparison of all ideas
- Every `save` stores the idea in the registry folder (one `<slug>.json` per idea; earlier
  scores are kept as history with their framework version) and rebuilds the results page
  `MOAT-DIGGER.html` there (built by `scripts/page.py`). The page has key figures, the ranking
  by Reachable backed with the gates, the dig-effort charts, the money charts (red below zero,
  green above), the moat and threat grids and every dig plan. Assessments older than 6 months
  are marked stale. An idea with `"status": "closing ..."` or `"killed ..."` stays in the
  ranking, greyed, and leaves the charts.
- For the comparison ("show all ideas", "moat table"), run
  `python3 scripts/moat_digger.py table`, give the Overview table in chat and point to the
  page, which opens in any browser.
- Ideas without a project folder: keep the JSON and the two .md files in one folder per idea
  next to the registry (for example `~/moat-digger/ideas/<slug>/`).

## 6. Several projects
Run the skill in each project's own session with the brief in `references/data-gathering.md`
section 5. When all have saved to the same registry, run `table` and show the comparison.
