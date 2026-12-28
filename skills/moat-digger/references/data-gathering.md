# Before scoring: collect the business specs

The score is only as good as these facts. Collect them first and write them into
`STARTUP-DESCRIPTION.md` (or update it if it exists).

## 1. Sources, in this order
1 - The project's own instruction and memory files (CLAUDE.md and similar).
2 - Tracker, roadmap, decision logs (decisions carry dates).
3 - Strategy, pricing, offer, positioning and fundraise docs; research reports.
4 - Meeting transcripts and debriefs (quotes with timestamps).
5 - Offers and emails saved in the project.
6 - The live site, pricing page and product itself.
7 - Real numbers: the payment provider, the database, analytics, search statistics (read-only
    queries).

Get facts yourself before asking the founder. If something important stays unknown, write it as
an open question in the file and continue with an explicit assumption.

## 2. Three states for every item
| State | Meaning | Needs |
|---|---|---|
| CURRENT | Exists and is used or paid for today | Number, date, source |
| PLANNED | Decided | Decision date and where it is written |
| IDEA | Discussed, not decided | Who raised it, when |

Never present a plan or an idea as current. The Today score uses CURRENT only; Reachable uses
CURRENT plus PLANNED; Stretch may use IDEAS.

## 3. Items to collect
| # | Item | Feeds |
|---|---|---|
| 1 | Value proposition in one sentence | Intake |
| 2 | Customer groups: paying now (count), using now (count), planned | Intake, V7 |
| 3 | How AI affects the customers' own business | V7, V8, V9 |
| 4 | Pricing model and prices, current and planned | Seat-collapse cap, V8 |
| 5 | Revenue, paying customers, active users: number, date, source | Evidence |
| 6 | Core workflow and the 3 features customers actually use (usage data where possible) | V1, V2 |
| 7 | Upstream platforms and dependencies: who could ship this as a free feature | V4, V6 |
| 8 | Data stored, and whether a customer could export it and leave | M2, M7 |
| 9 | Real-world actions the product takes versus read-only output | M3 |
| 10 | Is the output trusted without checking; what an error costs | M4 |
| 11 | Regulatory, certification and compliance footprint | M5 |
| 12 | Other parties who must be in it (clients, partners, teams) | M6 |
| 13 | Data that improves for all customers when one customer uses it | M7 |
| 14 | Operational upkeep: pipelines, scrapers, deliverability, manual work | M8 |
| 15 | Distribution: channels, partners, who recommends it | M1 |
| 16 | Competitors and free substitutes (including chat assistants) | V2, V3, V6 |
| 17 | Team, time available, ownership and rights (code, data, resale); the team's unfair access to partners, regulators or data | Risks, Reachable moats |
| 18 | Evidence of demand: commitments and payments only, and from whom (stranger or network) | Gate 1 |
| 19 | Who pays, how much, and did any pay full price without a personal favour; renewals, churn, usage over time | Gate 1 |
| 20 | Unit economics: revenue, payment and payout fees, AI and hosting costs, refunds, support time; gross margin; cost to win a customer | Gate 2 |
| 21 | Price increases tried and what happened | Gate 2, pricing power |
| 22 | Legal position: licences needed and held, counsel's written opinions (date, scope), money held for others, personal data, terms, open legal questions | V11, M5 |
| 23 | Business model incumbents cannot copy without hurting themselves (name the rival) | M9 |
| 24 | Exclusive access: contracts, data sources, patents, key people | M10 |

"Would use", "sounds interesting" and compliments are opinions, not demand. Free pilots and
money from friends are goodwill, not demand. Every fact comes from a source opened in the
session, or is marked **unverified** or **hypothesis**.

## 4. Where the files go
Project root, or the folder where the project keeps business docs. Save only; do not commit or
push unless the founder says so. **Client repositories** (code owned by a client): never commit
business or resale analysis there. Use a git-ignored folder, or one folder per idea next to the
registry (for example `~/moat-digger/ideas/<slug>/`).

## 5. Brief for running it in another project's session
When several projects are assessed, each in its own session, give every session a brief with:
- first line: "Run the moat-digger skill on <project>, save the results as .md files in
  <folder>, and report back when ready.";
- goal and done condition (`moat_digger.py save` ran, the project shows on the results page);
- read first: this skill (SKILL.md, references/rubric.md, this file), the sample in the
  repository's `examples/` folder, the project's own key documents by name;
- the project-specific meaning of Today, Reachable and Stretch;
- where to save (with the client-repository rule when it applies);
- rules: save only, no messages to outside people;
- report back: the scores Today, Reachable and Stretch, threats scored 2, reachable moats, file
  paths, what stayed unverified, open questions.
