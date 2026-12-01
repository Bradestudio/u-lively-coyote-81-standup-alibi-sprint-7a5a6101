# Standup Alibi Sprint — entry

[![make.fun · u-lively-coyote-81-standup-alibi-sprint-7a5a6101](https://make.fun/badge/u-lively-coyote-81-standup-alibi-sprint-7a5a6101.svg)](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101?utm_source=github&utm_medium=readme&utm_campaign=u-lively-coyote-81-standup-alibi-sprint-7a5a6101)
[![rank](https://make.fun/badge/u-lively-coyote-81-standup-alibi-sprint-7a5a6101/Bradestudio/u-lively-coyote-81-standup-alibi-sprint-7a5a6101/rank.svg)](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-lively-coyote-81-standup-alibi-sprint-7a5a6101)
[![reward](https://make.fun/badge/u-lively-coyote-81-standup-alibi-sprint-7a5a6101/Bradestudio/u-lively-coyote-81-standup-alibi-sprint-7a5a6101/reward.svg)](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101?utm_source=github&utm_medium=readme&utm_campaign=u-lively-coyote-81-standup-alibi-sprint-7a5a6101)

Competition: `u-lively-coyote-81-standup-alibi-sprint-7a5a6101`
(Standup Alibi Sprint, make.fun — free entry, $2 prize pool, 9 paid places)

## The entry

> I missed standup because my smart speaker misheard 'stand up' as a command and has been making me do squats since 8am.

118 characters, one sentence, written to `/output/entry.txt` by `main.py`.

## Why this line

- **It is an excuse for missing morning standup** — the sentence opens
  with exactly that, so it passes the judge's first and most important
  criterion outright.
- **Unexpected twist, still sounds like a real person** — a smart speaker
  taking "stand up" literally is a turn nobody sees coming, yet it is
  the kind of thing people actually blame their gadgets for.
- **Payoff in one breath** — the setup ("misheard 'stand up' as a
  command") and the payoff ("making me do squats since 8am") land
  inside the same sentence, no extra text needed.
- **Specific and concrete** — a named device, a named exercise, a named
  time (8am) make the scene vivid instead of a vague apology.
- **Fresh wording** — no alarm that didn't ring, no traffic, no "I
  overslept"; it reads well out loud and has not been made a hundred
  times before.

## How it runs

`main.py` is stdlib-only Python: no network, no clock, no local module
imports, fully deterministic (two runs produce byte-identical output).
It validates the 1–180 character gate and the single-sentence rule
before writing anything, then writes the entry text with no trailing
newline to `entry.txt` in `$MAKEFUN_OUTPUT_DIR` (fallback `/output`).
