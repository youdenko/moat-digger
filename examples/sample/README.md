# Sample: Invoice Reminder (an invented example)

This idea and all of its numbers are invented. The folder only shows what the input looks
like and what the script gives back.

## The idea
Automatic payment reminders for freelancers, EUR 9 a month.

## What comes out
| | Today | Reachable claimed | Reachable backed by a dig plan | Stretch |
|---|---|---|---|---|
| Score (0-100) | 0 | 2 | 0 | 21 |

- Overall verdict: blocked, prove demand first. Nobody has paid; three people only said they
  have the problem (demand level 1 of 5).
- Threats at the highest level: a rival can match it fast, accounting packages can add it, and
  a chat assistant already writes reminders.
- The dig plan has 146 hours of work. Four of the claimed improvements have no plan behind
  them, so they do not count: that is the gap between "claimed" and "backed".
- Money view at the placeholder rate of EUR 100 an hour: no break-even in 36 months.

A verdict like this means: do not build yet. Run the one test in the file first (ten strangers
pay in advance within four weeks), and stop if it fails.

## Run it yourself
```bash
python3 skills/moat-digger/scripts/moat_digger.py score examples/sample/moat-scores.json
```
