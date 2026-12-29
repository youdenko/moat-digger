# Sample board: five invented ideas

None of these companies exist, and all numbers are invented. The folder shows what the input
files look like and how different ideas end up on one board.

![The sample board](dashboard.png)

| Idea | What it is | Backed score | What stops it |
|---|---|---|---|
| [Lift Logbook](lift-logbook.json) | A digital inspection logbook for lift maintenance firms | 41 | Nothing yet. The dullest idea on the board, and the only one with customers who stay |
| [Single Sock Exchange](single-sock-exchange.json) | Post your widowed sock, get back a matching one | 13 | Strangers pay EUR 4 and the postage costs EUR 5. Every happy customer makes it poorer |
| [This Could Be an Email](this-could-be-an-email.json) | An agent that joins your meeting, ends it and sends the email instead | 11 | Everybody loves the demo, nobody has paid |
| [Invoice Reminder](moat-scores.json) | Automatic payment reminders for freelancers | 0 | Nobody has paid, and a chat assistant writes the reminders for nothing |
| [Houseplant Apologies](houseplant-apologies.json) | Photograph your dying plant and the app writes it an apology | 0, killed | 300 likes, no payment, and the end user is usually dead by the second visit |

## What to look at
- **The gates decide before the score.** The sock exchange is ahead of the meeting agent and
  AI cannot copy it, but it is still blocked: it loses money on every sale.
- **"Backed" is lower than "claimed".** A claimed improvement without a work plan does not
  count. For Lift Logbook that is the gap between 47 and 41.
- **The best idea is not the most fun one.**

## Build the board yourself
```bash
python3 skills/moat-digger/scripts/moat_digger.py table --registry examples/sample
```

Then open `examples/sample/MOAT-DIGGER.html` in your browser. For the full result of one idea:

```bash
python3 skills/moat-digger/scripts/moat_digger.py score examples/sample/lift-logbook.json
```
