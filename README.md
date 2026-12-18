# The Funniest Excuse for Missing a Meeting

[![make.fun](https://make.fun/badge/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65.svg)](https://make.fun/bounty/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65)
[![rank](https://make.fun/badge/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65/fouroneadoa/excuse-meeting-1218/rank.svg)](https://make.fun/bounty/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65)
[![reward](https://make.fun/badge/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65/fouroneadoa/excuse-meeting-1218/reward.svg)](https://make.fun/bounty/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65)

## Entry

> I was trapped in an elevator with Kevin from Accounting, who explained our meeting so thoroughly I thought I'd attended.

One sentence, 20 words, 120 characters. The narrator never reached the
meeting room — but Kevin's elevator briefing was so complete that they
walked out honestly believing they had already attended.

## Run

```sh
MAKEFUN_OUTPUT_DIR=./output python3 main.py
cat ./output/entry.txt
```

`main.py` (Python standard library only) validates the entry — exactly
one sentence, at most 20 words, 1–150 characters — then writes it with a
trailing newline to `entry.txt` in `MAKEFUN_OUTPUT_DIR`, falling back to
`OUT_DIR`, then `./output`.
