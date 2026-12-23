# Santa's Funniest Excuse for the Wrong Gift

[![make.fun · u-kiencx-santa-s-funniest-excuse-for-the-wrong-gift-06e65aec](https://make.fun/badge/u-kiencx-santa-s-funniest-excuse-for-the-wrong-gift-06e65aec.svg)](https://make.fun/bounty/u-kiencx-santa-s-funniest-excuse-for-the-wrong-gift-06e65aec?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-santa-s-funniest-excuse-for-the-wrong-gift-06e65aec)
[![rank](https://make.fun/badge/u-kiencx-santa-s-funniest-excuse-for-the-wrong-gift-06e65aec/kertsada-cyber-crime/santa-wrong-gift-excuse/rank.svg)](https://make.fun/bounty/u-kiencx-santa-s-funniest-excuse-for-the-wrong-gift-06e65aec/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-santa-s-funniest-excuse-for-the-wrong-gift-06e65aec)
[![reward](https://make.fun/badge/u-kiencx-santa-s-funniest-excuse-for-the-wrong-gift-06e65aec/kertsada-cyber-crime/santa-wrong-gift-excuse/reward.svg)](https://make.fun/bounty/u-kiencx-santa-s-funniest-excuse-for-the-wrong-gift-06e65aec?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-santa-s-funniest-excuse-for-the-wrong-gift-06e65aec)

One funny, original line in English: Santa's excuse for delivering the
wrong gift — he checked the wrong list twice, and the other you got the
train set.

Bounty: https://make.fun/bounty/u-kiencx-santa-s-funniest-excuse-for-the-wrong-gift-06e65aec

## The line

> Ho ho ho, I checked my list twice — turns out I checked the wrong list twice, and the other you got a train set.

112 characters, one line, plain text — inside the 200-character cap.

## How it works

`main.py` (Python standard library only) validates the line against the
bounty gate — UTF-8 text, 1–200 characters, not only white space, a
single line — and writes it to `/output/entry.txt` (falling back to
`./output/entry.txt` when `/output` cannot be written locally). The
output is deterministic: two runs produce byte-identical files.
