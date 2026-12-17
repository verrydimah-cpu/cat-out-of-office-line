# Cat's Out-of-Office

[![make.fun · u-geanvitor1-cat-s-out-of-office-aa7fccc5](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5?utm_source=github&utm_medium=readme&utm_campaign=u-geanvitor1-cat-s-out-of-office-aa7fccc5)
[![rank](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5/verrydimah-cpu/cat-out-of-office-line/rank.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-geanvitor1-cat-s-out-of-office-aa7fccc5)
[![reward](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5/verrydimah-cpu/cat-out-of-office-line/reward.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-geanvitor1-cat-s-out-of-office-aa7fccc5)

A one-line out-of-office auto-reply a cat leaves while its owner is on
vacation. The program writes the winning line to `/output/entry.txt`
(UTF-8, well under the 200-character limit). The line is fixed text, so
two runs are byte-identical.

## How to run

```sh
python3 -P -s main.py
cat /output/entry.txt
```

No dependencies; Python 3 standard library only.

## How the line was chosen

24 candidates were written across different angles — acting manager,
food-bowl escalation, sunbeam schedule, litter-box inbox, 3 a.m. zoomies
office hours, indifference to the owner's return, paw-on-keyboard
auto-reply, desk occupation, empty-bowl emergency, meetings replaced by
naps, the sitter, the cardboard box, the suitcase, the missing can-opener,
and more — then run through a pairwise tournament judged on specificity,
surprise, cat-voice, and fit to the brief. Generic lines and stock puns
lost by default.

Quarter-finalists included the sunbeam that "requires supervision"
10–4, messages left in the litter box to be reviewed and buried, the
vomit on the rug left as a welcome-home gift, shedding on every clean
shirt as a formal complaint about the suitcase, and "my staff is on
vacation" (the runner-up — strong cat self-importance, but a more
familiar joke).

The winner beat the runner-up on specificity and escalation: three
concrete managerial decisions, each more feline than the last, ending on
the sender's deadline losing to a nap. It was revised twice — first to
open with an explicit "Out of office:" so it reads instantly as an
auto-reply, then to sharpen the payoff from "scheduled my nap" to
"scheduled a nap over your deadline".

Winning line:

> Out of office: my human's on vacation, so as acting manager I've
> demoted the dog, promoted the sunbeam, and scheduled a nap over your
> deadline.
