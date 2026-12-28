# Moat Digger

A skill for your AI agent. It turns the agent from a builder into a co-founder, the kind that
has not fallen in love with your idea.

## Why: Schrödinger's Startup Box
The skill comes with an article. In short:

- **Your startup is the cat in the box.** As long as it stays in your head or in your
  "garage", it is brilliant and worthless at the same time. And while the lid stays on, you get
  to believe the half you like better.
- **Lifting the lid costs one afternoon.** That has been known since The Lean Startup (2011):
  describe the product on one page as if it existed, send some visitors there, and count who
  wants it. Even the most famous garage sold first: in 1976 a computer shop ordered fifty Apple
  machines before one of them existed.
- **Now everybody can build what nobody asked for.** With AI anybody can make that one page
  before lunch. So what does everybody make? The whole product, with the login, the settings
  page and the dark mode.
- **The garage was never a place. It is a virus.** Building is the most respectable hiding
  place ever invented: it looks like work, it feels like work, and in the evening you are
  honestly tired. A bug never looks you in the eye and says "No". A customer does.
- **Friends are not a market.** Ask them if they like your idea and of course they do. They
  like you. That is how founders mistake validation from friends for product-market fit.
- **Ten thousand AI messages do not fix it.** AI can knock on every door in the world in a
  single night. It cannot yet make somebody open the door, trust you, and pay.
- **So open the box while it is cheap.** Do it while it costs you an afternoon and a bit of
  pride, and not a year of your evenings.

Read the full article: [Schrödinger's Startup Box](https://youdenko.com/moat-digger/) by
Konstantin Youdenko.

## What it does
In about half an hour it asks the questions you would rather skip:
- Who has this problem today, and what do they pay for it now?
- Could a chat with an AI already do the job for nothing?
- How fast could somebody copy it?
- Has a stranger ever paid?

Many ideas end right there, and that is the point: half an hour instead of a year.

If yours survives, it digs on, for the moat: what still protects you when ten other people
build the same thing next month.

## What it cannot do
It can tell you that the cat is probably dead, and that is all it can tell you. To find one
alive, you have to take the lid off all the way: show a real person what you have, and ask:
would you pay for this?

- It is not proof. The scores are judgement written down in a strict form. The framework is
  young and its verdicts have not yet been checked against outcomes.
- It is not kind. Zero threats plus two moats at 8 of 10 scores only 44 of 100. Read the shape,
  not only the number.

## Credit
The list of attacks and the moats come from the work of Rob Walling and Einar Vollset: the 10
ways AI can attack a software business and the 8 moats that still hold, from their MicroConf
talk ["The Only SaaS Moats Left in 2026"](https://www.youtube.com/watch?v=KpILHX2D-AA) and
their field guide ["Moats in the Age of AI"](https://microconf.com/moats). Read those first.
This repository names their concepts and points to their guide; it does not reproduce it.

Every other source (7 Powers, NFX, a16z, The Mom Test, First Round and more) is listed in
[sources.md](skills/moat-digger/references/sources.md).

## How it works
A new idea starts with the kill screen: five questions in about 30 minutes, ending in one of
three verdicts.

| Verdict | What it means |
|---|---|
| KILL | Stop. The reason fits in one line |
| TEST FIRST | One test, a date, a budget in hours, and the result that counts as a pass, all written down before the test starts. The date is never moved |
| DIG | The idea is worth the full assessment |

The full assessment asks four questions, and the weakest answer decides:
1 - Is there demand worth defending?
2 - Does each sale make money?
3 - Can someone official stop it?
4 - Will it survive AI and copycats?

What Moat Digger adds around the moats:

| Addition | What it does |
|---|---|
| A demand gate | The verdict stays "blocked" until a stranger has paid. Compliments, waitlists, free pilots and money from friends do not count |
| An economics gate | Margin after all costs, payback and retention are checked before any moat is discussed |
| Legal exposure as a threat | A missing licence can cap the score, whatever the moats |
| A dig plan | A future score counts only when a plan with hours and a first proof stands behind it ("Reachable backed" next to "Reachable claimed") |
| A money view | Your own future hours are counted at your hourly rate as income given up. You get the break-even month and the number of sales a month needed to break even by month 24 |
| One registry | All your ideas in one folder and on one results page, ranked against each other, with history |

## Install
You need Claude Code (or another agent that reads skills) and Python 3. The scripts use the
standard library only.

1 - Copy the folder `skills/moat-digger` into your skills folder, for example
    `~/.claude/skills/moat-digger`.
2 - Set your own hourly rate in EUR: what an hour of your time earns elsewhere.

```bash
export MOAT_DIGGER_RATE=80
```

3 - Optional: choose where your ideas are stored (default `~/moat-digger/assessments`).

```bash
export MOAT_DIGGER_REGISTRY=~/moat-digger/assessments
```

## Use
Ask in plain words:
- "Run the kill screen on this idea: ..."
- "Assess this project with Moat Digger."
- "Show the moat table."

The skill collects the facts, scores the gates, threats and moats, writes
`STARTUP-DESCRIPTION.md` and `MOAT-ASSESSMENT.md`, and saves the scores. The script can also be
run by hand:

```bash
python3 skills/moat-digger/scripts/moat_digger.py score examples/sample/moat-scores.json
```

```bash
python3 skills/moat-digger/scripts/moat_digger.py save examples/sample/moat-scores.json
```

```bash
python3 skills/moat-digger/scripts/moat_digger.py table
```

`score` is a dry run, `save` stores the idea and rebuilds the results page `MOAT-DIGGER.html`
in the registry, `table` prints the comparison of all saved ideas.

## Example
[examples/sample](examples/sample/README.md): an invented idea that shows the input file and
the result. It scores 0 today, 2 as claimed and 0 once only the planned work counts.

## Files
| Path | What |
|---|---|
| `skills/moat-digger/SKILL.md` | The procedure the agent follows |
| `skills/moat-digger/references/rubric.md` | Gates, threats, moats, scoring rules, formula |
| `skills/moat-digger/references/data-gathering.md` | Which facts to collect before scoring |
| `skills/moat-digger/references/sources.md` | Where each idea comes from |
| `skills/moat-digger/scripts/moat_digger.py` | Score calculator and registry |
| `skills/moat-digger/scripts/page.py` | Builds the results page |

## Licence
MIT, see [LICENSE](LICENSE). The talk, the field guide and the other sources belong to their
authors; this repository holds only our own text and code.
