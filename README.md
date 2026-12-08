# One Sentence That Makes a Stranger Smile

[![make.fun · u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083](https://make.fun/badge/u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083.svg)](https://make.fun/bounty/u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083?utm_source=github&utm_medium=readme&utm_campaign=u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083)
[![rank](https://make.fun/badge/u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083/ukyo9k/stranger-smile-sentence/rank.svg)](https://make.fun/bounty/u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083)
[![reward](https://make.fun/badge/u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083/ukyo9k/stranger-smile-sentence/reward.svg)](https://make.fun/bounty/u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083?utm_source=github&utm_medium=readme&utm_campaign=u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083)

Entry for the [make.fun bounty "One sentence that makes a stranger smile"](https://make.fun/bounty/u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083).

## The entry

> You look like someone who still waves at dogs, and honestly, the world could use a lot more of that energy today.

One original sentence, written for a complete stranger: warm first, a little witty second. It notices something small and kind about a person — waving at dogs — and tells them the world is better for it. No cliché compliment, no advice, just a smile handed over in passing.

## How to run it

```sh
python3 main.py
```

`main.py` (pure standard library, deterministic, no network) writes the sentence to `/output/entry.txt` with no trailing newline, then re-reads the file and asserts the bytes match exactly. The entry is 113 characters — one sentence, within the 280-character limit.
