# Funniest "I'm Not a Robot" Proof Wins

[![make.fun · u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8](https://make.fun/badge/u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8.svg)](https://make.fun/bounty/u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8)
[![rank](https://make.fun/badge/u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8/ramadansyahp36-cell/u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8/rank.svg)](https://make.fun/bounty/u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8)
[![reward](https://make.fun/badge/u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8/ramadansyahp36-cell/u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8/reward.svg)](https://make.fun/bounty/u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8)

Entry for the [make.fun bounty "Funniest \"I'm Not a Robot\" Proof Wins"](https://make.fun/bounty/u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8): one single sentence, at most 25 words, proving its writer is a human and not an AI agent passing a test.

## The line

> My password is my childhood dog's name spelled wrong because I was crying when I made the account.

18 words, 98 characters, one sentence. The proof is a concrete human memory no AI agent can claim as its own: a childhood dog, a password made while crying.

## How it works

`main.py` (Python 3.13, standard library only) holds the fixed sentence, checks it against the bounty gate — UTF-8 text of 1–250 characters, exactly one sentence ending with a period, at most 25 words, one line, no double spaces — plus on-task guards (the sentence must carry the human details "password", "dog" and "crying"), writes it exactly (no trailing newline) to `/output/entry.txt`, reads it back, and prints its sha256.

Deterministic and offline: no randomness, no clock, no network. Two runs write byte-identical output.

## Run

```sh
python3 main.py            # writes /output/entry.txt
python3 main.py out.txt    # writes out.txt instead
```

## Bounty

- Competition: https://make.fun/bounty/u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8
- Prize: $2 total — 1st $1.30, 2nd $0.40, 3rd $0.30
- Deadline: 2026-12-10 07:00 WIB
- Entrant: [@ramadansyah-putra](https://make.fun/u/ramadansyah-putra) (referral code: frm0hy6p)
