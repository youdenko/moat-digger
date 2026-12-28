# Moat Digger rubric (version 2)

## Credit, and what to read first
The 10 ways AI can attack a software business and the 8 moats that still hold are the work of
Rob Walling and Einar Vollset:
- talk "The Only SaaS Moats Left in 2026" (MicroConf), https://www.youtube.com/watch?v=KpILHX2D-AA
- their field guide "Moats in the Age of AI", https://microconf.com/moats
- Einar Vollset's talk "SaaS Moats in the AI Era: Sell the Outcome, Not the Tool",
  https://www.youtube.com/watch?v=81j1sV32Wng

Read their material first. This rubric names their concepts and points to their guide; it does
not replace it. Moat Digger adds what stands around the moats: two gates that come before them
(demand and economics), a legal threat, three moats from Hamilton Helmer's 7 Powers, scoring
rules against inflated scores, a dig plan and a money view. All other sources are in
`sources.md`.

Their starting point, in our words: AI is available to everyone at the same moment (the
founder, the customers, the rivals, the platforms), so code alone no longer defends a product.
Their estimate is that 10 to 20 percent of SaaS companies will go to zero, plateau or decline
because of AI. Their advice is several moats or one very strong one, and each moat is a scale,
not a yes or a no.

## Four questions (all must pass; the weakest one decides)
| # | Question | Measured by | Fails when |
|---|---|---|---|
| 1 | Is there demand worth defending? | Demand evidence, level 0-5 | Level 2 or lower: no stranger has paid |
| 2 | Does each sale make money? | Economics check | Gross margin below the floor |
| 3 | Can someone official stop it? | V11 legal exposure | V11 = 2 |
| 4 | Will it survive AI and copycats? | 11 threats, 11 moats, score 0-100 | Score 40 or lower |

A moat around an empty castle is worth nothing: never let a good moat score hide a failed gate
(Bessemer: read the shape, do not average).

## Gate 1: demand evidence (0-5)
Built from The Mom Test, Osterwalder's evidence strength, the Superhuman 40% test and First
Round's Levels of PMF. Score what customers did, never what they said.
| Level | Evidence | Examples |
|---|---|---|
| 0 | Opinions | Compliments, "would use", likes, survey interest, waitlist sign-ups |
| 1 | Past behaviour | They already spend time or money on this problem today (named, specific), but have committed nothing to you |
| 2 | Commitment, not money; or money from friends | Free pilots, letters of intent, introductions, hours of their time; payments only from friends, investors, partners or the founders' network |
| 3 | Money from strangers | At least one customer outside the network paid a real price (not a token, not a favour) |
| 4 | Repeat and retention | Several paying customers keep paying or renew; usage holds (cohort curve flat; gross revenue retention 80% or more); or 40% or more of active users "very disappointed" without it (about 40 answers) |
| 5 | Pull | New customers arrive without founder favours: inbound demand, more than 10% from referrals, revenue from existing customers grows (net retention above 100%), no heavy custom work per customer |

Caps (the lesson behind version 2: in a real case, friendly validation was mistaken for
product-market fit):
- "would", "interesting", "send me more" = level 0, whoever says it.
- Free pilots, and payments from people who know the founders, stop at level 2.
- One paying customer stops at level 3. A first customer is not proof of good revenue: that is
  what levels 4-5 and the economics check are for.
- Several groups can disagree (the end users love it, the business that must sign never paid):
  score the party who decides to buy and pays, and note the other.

## Gate 2: economics check (pass, watch, fail, unknown)
Measure after payment fees, hosting, AI costs, payouts, refunds and support, before salaries.
| Measure | Pass | Watch | Fail |
|---|---|---|---|
| Gross margin, software | 70% or more | 50-70% | below 50% |
| Gross margin, marketplace or payments (of net revenue, not of money moved) | 50% or more | 20-50% | below 20% |
| Contribution per customer or order | positive | about zero | negative |
| LTV to CAC (lifetime gross profit to cost of winning a customer) | 3 or more | 1-3 | below 1 |
| CAC payback | 18 months or less | 18-36 | more than 36 |
| Gross revenue retention | 80% or more | 60-80% | below 60% |
| Price versus build cost (SaaS Fragility) | Rebuild takes months and costs more than years of the price | | A customer rebuilds it in a week for less than a month's price |
| Keeps the surplus (Bessemer) | Can raise prices without losing customers | Unclear | Rivals or customers push the price to cost |

- **unknown**: no revenue yet. Then check the plan: at the planned price and a realistic volume,
  does gross margin pass? If the plan fails on paper, mark **fail (plan)**.
- Sources: First Round Levels of PMF (gross margin 50% at "developing", 60-70%+ at "strong";
  payback under 18 months), BCG (retention below 80% = transactional), benchmark compilations
  (median SaaS gross margin about 75%, LTV to CAC 3). The marketplace floors are judgement.
- Pricing power is the proof of a moat, not a moat (Morningstar): a famous brand that cannot
  charge more is not a moat.

## The 11 threats (0 = immune, 1 = moderate, 2 = high)
V1 to V10 are the ten attacks of the talk, in the order of its slides (the field guide swaps 9
and 10; the meaning is the same). The names and the questions below are our wording; the guide
has its own question for each attack on page 2.

**Supply side (more supply turns the product into a commodity), weight 1 each, max 12**
| # | Threat | Ask |
|---|---|---|
| V1 | Customer builds it with AI | Which few features does a typical customer really use, and could they rebuild just those with AI coding tools? |
| V2 | Competitor reaches parity | How long would a new rival need to match the core: weeks or years? Could someone buy or build it within 60 days (SFAI Labs)? |
| V3 | Open source, deployed with AI | Is there an open-source project in the category, is it improving fast, and can a non-technical buyer now install it with an AI coding assistant? |
| V4 | Upstream platform ships it | Does the product sit on top of a system the customer already runs (CRM, ERP, POS, payments, portal), and could that system add the feature and bundle it? |
| V5 | Agencies build custom versions | Would a custom build by an agency now cost a large customer less than the subscription? |
| V6 | AI model providers absorb it | What is left of the product if a new model release does the core job directly? Model test (SignalFire): if models got much better tomorrow, would the product be worth more or less (2 = less)? |

**Demand side (the customers' ability to pay shrinks), weight 3.5 each, max 8**
| # | Threat | Ask |
|---|---|---|
| V7 | Customers go out of business (KILL-SWITCH) | Is the customers' own industry shrinking because of AI? The activity can grow while the companies that pay for it disappear |
| V8 | Seats shrink | Is the price tied to the number of people in a team that AI makes smaller? Model the ten largest customers with half the team |
| V9 | The task disappears (KILL-SWITCH) | Does the work the product supports still exist once AI does it directly? Permanence test (SignalFire): is the problem still there when intelligence is nearly free? |
| V10 | Human users replaced by AI agents | Are the people who use the screens being replaced by agents? a16z test: a tool where people only enter data is more exposed than one agents must read and write through |

V8 and V10 can turn into opportunities: if AI replaces the users, build that AI and sell it (see
Offense).

**Legal (added by Moat Digger), weight 3.5, max 2**
| # | Threat | 0 | 1 | 2 |
|---|---|---|---|---|
| V11 | Legal and regulatory exposure | No licence needed or already held, confirmed by counsel in writing; standard contracts and data processing agreements in place | Grey zone, fixable within 12 months: unclear whether a licence is needed, personal data in a new region, terms out of date, missing data processing agreements, an AI Act high-risk use needing an assessment | An activity that needs a licence the company lacks, or could bring fines or an order to stop: holding or moving customer money without a payment or money-transmission licence, unlawful fee or tip practices, an AI Act prohibited use |

V11 is not a moat in reverse: a licence that is held and hard to get also scores as moat M5.
We found no public framework that scores legal risk this way (a short search in December 2026,
not a full one); this scale is our own.

## The 11 moats (0-10, with strict anchors)
M1 to M8 are the eight moats of the talk, in its order. The three bands per moat follow the
scoring specification named under "Score"; the wording and the extra tests are ours. M9, M10 and
M11 come from Helmer's 7 Powers.
| # | Moat | 0-2 | 3-6 | 7-10 |
|---|---|---|---|---|
| M1 | Advisor networks and trusted brand | Sold only direct; nobody outside the company recommends it; the name is unknown | Some advisers or partners recommend it now and then; the name is known but does not raise the price | Professionals outside the company (accountants, agencies) insist on it for their own clients; or buyers pay more because of the name (NFX 2025: trust matters more when AI products look alike) |
| M2 | System of record | Holds no state of its own, or only shows data that lives elsewhere; everything leaves in a file | Keeps history, while the master data lives in another system | The business runs on it day to day; other systems, devices or automations depend on its state; when it stops, work stops |
| M3 | Authority to act | Shows and advises only | Prepares the action; a person approves each one | Carries out the action itself: pays, changes live prices, applies rules |
| M4 | Unchecked output | Produces drafts that people rework | Usually right; customers still check samples | Results with real penalties for errors (payroll, tax) that customers use without checking |
| M5 | Regulatory gateway | No approval or licence involved | Common compliance that any company obtains in months (SOC 2, GDPR basics): 3-4 at most | An approval the company holds itself (not its customers, not a partner) that takes 6 to 24 months or more: a registration, an accreditation, a financial or health licence |
| M6 | Multi-party network | A single user gets the whole value | Colleagues inside one company work together in it | Many separate parties (a league, a marketplace, a sector) would have to switch at the same moment, and they use only this product (NFX: if they use several products side by side, score lower) |
| M7 | Cross-customer learning loop | Each customer's data helps only that customer | Shared benchmarks or templates | Every case handled for one customer improves results for all others, and the lesson cannot be exported. a16z tests, all must pass for 7+: a rival cannot buy a starter dataset cheaply; more data still clearly improves the product; the data does not go stale fast; the next data point is not getting more expensive |
| M8 | Operational burden | An ordinary hosted application | Some data feeds or outside interfaces to keep alive | Constant dull operating work that pays off only across many customers: proxies, deliverability, physical logistics, payouts across countries |
| M9 | Counter-positioning (Helmer) | Same model as the incumbents | A different model the incumbent could copy at some cost | A model the incumbent will not copy because it would hurt its existing business (outcome pricing against per-seat incumbents). Usually lasts a few years against a named rival: name the rival |
| M10 | Cornered resource (Helmer) | Nothing exclusive | Preferred access that others could also negotiate | Exclusive and lasting access a rival cannot get on the same terms: an exclusive data source or contract, a patent, a scarce trust-gated dataset, a named key person tied in |
| M11 | Process power (Helmer) | Builds and delivers the way anyone with AI coding tools does; speed is expected of everyone | A repeatable way of working that customers notice (request to release in days, a fixed price per change, fewer errors), measured on own work; a rival could set up the same in months | Years of built-up routines, tools and know-how that make delivery clearly cheaper, faster or better than named rivals, measured against them, and slow to copy even when a rival can see it (Toyota's production system) |

M11 rules: score the benefit customers get from the process (time to a change, price per change,
errors), not how fast the founder feels. Without a measurement (request-to-release time, hours per
change, rework) M11 stops at 3. A process that lives in one person's head is a key-person risk as
well as a strength: say so. Helmer calls process power rare and slow to build, so 7 or more needs
years of evidence.

Not scored, but say so when they apply (Helmer, Morningstar): scale economies (unit cost falls with
volume), efficient scale (a niche so small that a second player cannot earn a return, common in
tiny vertical markets).

**Questions before scoring.** For M1 to M8, answer the gut-check question the field guide gives
for each moat (page 3 of the guide). For the three added moats:
| # | Question |
|---|---|
| M9 | Which named rival would hurt its own business by copying your model? |
| M10 | What do you have access to that a rival cannot get on the same terms? |
| M11 | How long from a customer's request to the change in use, at what price, and how does that compare with a named rival or agency? Could a rival copy the way you work within a year? |

**M7 in detail.** The talk calls the learning loop the most durable of the eight moats: lessons
from real events over real time, which a rival cannot recreate from synthetic data. Having a lot
of data is not the test; the loop is situation, action, result, correction. For 7 or more we
require all of these: what is learned at one customer improves results at the others; customers
can take their data with them but not the lessons; the learning goes on month after month. For a
product that does the work itself (Einar Vollset's talk), check as well that it takes the action,
sees what happened afterwards and changes its next action because of it.

**Moats that no longer count.** The field guide lists the old defences that AI has worn down
(amount of code, number of features, integrations, switching costs, familiar screens). Name the
ones a product still leans on, and score nothing for them.

## Scoring rules (against inflated scores)
1 - **Benefit and barrier** (Helmer): 5 or more only if the moat gives a benefit (customers stay or
    pay more) and a barrier (why a rival cannot copy it). A benefit without a barrier is a head
    start, 3-4 at most.
2 - Storing data is not being the system of record (2-3). Holding data that improves nothing
    across customers is not a learning loop (1-2). 7 or more only for a concrete barrier outside
    the code that exists today, or a named route to one.
3 - **Stage fit** (Helmer): before launch only M9 counter-positioning and M10 cornered resource
    can exist; the others come with customers. A pre-launch idea near 0 Today is correct.
    Exception: M11 counts before launch when the same process already delivers for paying
    clients (consulting work).
4 - Selling to regulated customers earns nothing on M5: the company must hold the approval itself
    (Panandika moat-analysis). A licence held by a partner (a payment provider, a bank) is theirs.
5 - **Confidence** per score: H (seen in data or documents), M (sourced but indirect), L
    (judgement). Every L needs a reason.
6 - **Sceptic pass** (SFAI Labs): after scoring, re-read every score of 5 or more as a buyer
    doing due diligence. A second pass usually lands 2-3 points lower in total; for investor or
    buyer material, let a fresh reviewer who has not seen your reasoning do this pass.
7 - **Moat trend** (Morningstar): one word for the strongest moats, widening, stable or
    narrowing, with the reason (an upstream platform closing in narrows it).
8 - Moats decay (Zeltser, AIPM Guru): scores older than 6 months are stale; re-score.

## Moves: from where you are to a moat
The idea of "from, to" moves and the first eight directions come from the talk; the wording here
is ours. Rows 9 to 12 are Moat Digger additions.
| # | From | To |
|---|---|---|
| 1 | A tool for one sector | The product that sector's advisers recommend |
| 2 | A tool for one task | The place where the records live |
| 3 | Reports and advice | Carrying out the action |
| 4 | A calculation people re-check | A result people rely on unchecked |
| 5 | Serving a regulated sector | Holding the approval yourself |
| 6 | One user per customer | Many parties in and around the customer |
| 7 | Stored data | Lessons that improve every customer's result |
| 8 | Infrastructure you keep alive | Operating work no customer wants to take over |
| 9 | Same model as the incumbent | A model they cannot copy without hurting themselves (Helmer) |
| 10 | Open data anyone can buy | An exclusive source or contract (Helmer) |
| 11 | A screen for people, priced per seat | An agent priced per result |
| 12 | Grey-zone legal set-up | Licensed partner structure, counsel's written opinion |

Order of moves: fix the weakest gate first (AIPM Guru: act on the weakest layer). Demand before
economics, economics before moats.

## Offense
Defence keeps a product alive; growth needs more. The field guide (page 4) and Einar Vollset's
talk describe three moves and playbooks per kind of company; read them there. In short, in our
words:
1 - **Build faster with AI.** Expected of everyone, so no advantage by itself.
2 - **Let AI agents use the product, and charge for it.** Test: ask an agent to solve the
    customer's problem without telling it the product's name. Does it choose the product?
3 - **Sell the finished work instead of the tool.** Budgets for labour are far larger than
    budgets for software, and doing the work builds the learning loop (M7) along the way. Being
    an AI worker is no defence by itself; the loop is.

Three checks we use from their material:
- The tenfold question: what would the product have to do for the same customer to be worth ten
  times its price?
- Per-seat pricing: model the ten largest customers with half the team. If the result frightens,
  price the work done (cases closed, calls handled) instead of the people.
- The ladder (after Einar Vollset's talk). Place the product on it: 1 - dashboard (shows, a
  person acts); 2 - assistant (drafts, a person decides); 3 - worker (decides and acts);
  4 - compounding worker (each result improves the next action, across customers).

The field guide also has its own short scorecard (page 5): the eight moats scored 0-10 with
evidence, and three outcomes. It has no 0-100 formula; ours is below.

The talk's closing test, paraphrased: suppose a rival copied all of the code within a month. How
long would it need to rebuild everything around it: the commercial ties, the approvals, the
operations?

## Score (computed by `scripts/moat_digger.py`)
Base, bonus and penalty come from an earlier 0-100 scoring specification built on the talk (see
`sources.md`); Moat Digger added M9, M10, M11, V11 and two caps.
- Base = (sum of the best 8 of the 11 moats) / 80 x 70. Nobody has all 11; counting the best 8
  keeps scores comparable when M9, M10 and M11 are 0. M11 left out = not assessed.
- Bonus = min(20, sum over all 11 moats of max(0, (M - 6) x 3.5))
- Penalty = (V1 + ... + V6) x 1 + (V7 + ... + V10 + V11) x 3.5
- Score = base + bonus - penalty, rounded half up, kept between 0 and 100.
- Caps:
  - kill-switch: V7 = 2 or V9 = 2 caps at 20 (change the customer group);
  - seat collapse: V8 = 2, V10 = 2 and per-seat pricing caps at 35;
  - legal: V11 = 2 caps at 40 (Moat Digger);
  - platform: V4 = 2 caps at 60 (from Panandika moat-analysis: when the platform ships your
    core feature, moat scores matter less).

The scale is strict: zero threats, two moats at 8 and the rest at 3 scores only 44. Read the
shape, not only the number.

**Headline: Reachable backed by a dig plan.** The script recomputes Reachable counting only the
changes that have a dig (route, timing, what must be true, first proof): a moat rises only as far
as a dig takes it, a threat falls only as far as a dig takes it. Today shows where the product
stands, Stretch what everything going right would give; Reachable backed is what can be dug.

| Score | Tier | Meaning |
|---|---|---|
| 0-20 | Terminal / Doomed | Demand is collapsing, or a thin layer on a model with no moats. Change the customer group, turn the product into the worker, or take the cash while it lasts |
| 21-40 | Critical Risk | Open to copies and platforms; no moat at 7 or more |
| 41-60 | Vulnerable | Leans on old defences (screens, features); build one or two real moats within 6-12 months |
| 61-80 | Defensible | At least one or two strong moats (7 or more) |
| 81-100 | Fortress | The customers' operating backbone, the layer that acts, or a learning loop that grows with use |

Below 20 without a kill-switch means "no moats yet", not "dying market": say which one it is.

## Overall verdict (the script prints it)
The first that applies:
1 - Kill-switch: change the customer group.
2 - V11 = 2: fix the legal set-up before anything else.
3 - Demand level 2 or lower: prove demand (strangers paying) before building moats.
4 - Economics fail: fix unit economics before building moats.
5 - Otherwise the tier, with "watch" items listed.
