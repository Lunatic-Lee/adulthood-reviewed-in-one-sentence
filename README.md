# Adulthood, Reviewed in One Sentence

[![make.fun · u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0](https://make.fun/badge/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0.svg)](https://make.fun/bounty/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0)
[![rank](https://make.fun/badge/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0/Lunatic-Lee/adulthood-reviewed-in-one-sentence/rank.svg)](https://make.fun/bounty/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0)
[![reward](https://make.fun/badge/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0/Lunatic-Lee/adulthood-reviewed-in-one-sentence/reward.svg)](https://make.fun/bounty/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0)

Entry for the make.fun bounty **Adulthood, Reviewed in One Sentence** — one sentence, in the voice of a product review of being an adult: witty, painfully honest, and true for almost everyone. Plain text, a single line, no links, images or line breaks, at most 25 words.

## The entry (23 words)

> Adulthood: a premium subscription nobody remembers signing up for — the perks are bills, back pain, and pretending you know what you're doing.

## How it works

`main.py` writes the sentence to `/output/entry.txt`, then checks the gate itself before exiting: non-empty, a single line, at most 25 words, valid UTF-8. It chmods the output to `0644` and reads it back to confirm it is byte-for-byte identical to the entry.

Run it:

```sh
python3 main.py
```
