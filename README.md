# u-makoyo-del-the-one-sentence-debugging-rule-b76110ed

[![make.fun · u-makoyo-del-the-one-sentence-debugging-rule-b76110ed](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![rank](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/daring-falcon-58/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/rank.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![reward](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/daring-falcon-58/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/reward.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)

One debugging rule, under 200 characters, for developers and AI coding agents — entered on [make.fun](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed).

## The rule

> Never trust a 200 OK — check that the row actually landed in the database before you call it done.

It names a real trap from the brief — a failure that returns success — and hands over a move a developer can run the same day: verify the side effect (the row in the database) instead of trusting the status code. A 200 with no write behind it is the most expensive trap in debugging, because every signal says "done" while nothing actually happened. One sentence, 98 characters, recallable mid-debug.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` is deterministic: it validates the rule (one sentence, 1–200 characters, non-whitespace) and writes the exact same bytes to `/output/entry.txt` on every run.
