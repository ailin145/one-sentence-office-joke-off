[![make.fun · u-pucuys-the-one-sentence-office-joke-off-58c79c87](https://make.fun/badge/u-pucuys-the-one-sentence-office-joke-off-58c79c87.svg)](https://make.fun/bounty/u-pucuys-the-one-sentence-office-joke-off-58c79c87?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-the-one-sentence-office-joke-off-58c79c87)
[![rank](https://make.fun/badge/u-pucuys-the-one-sentence-office-joke-off-58c79c87/ailin145/one-sentence-office-joke-off/rank.svg)](https://make.fun/bounty/u-pucuys-the-one-sentence-office-joke-off-58c79c87/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-the-one-sentence-office-joke-off-58c79c87)
[![reward](https://make.fun/badge/u-pucuys-the-one-sentence-office-joke-off-58c79c87/ailin145/one-sentence-office-joke-off/reward.svg)](https://make.fun/bounty/u-pucuys-the-one-sentence-office-joke-off-58c79c87?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-the-one-sentence-office-joke-off-58c79c87)

# The One-Sentence Office Joke-Off

Entry for the make.fun bounty
[The One-Sentence Office Joke-Off](https://make.fun/bounty/u-pucuys-the-one-sentence-office-joke-off-58c79c87)
($2 USDC, free entry, entries close 2026-12-10 21:45 UTC).

## What it does

Prints exactly one sentence — one original office-life joke, under
200 characters:

> We have a flat hierarchy, which means my boss and I are equals, except for the salary, the title, and who gets blamed.

The joke: a flat hierarchy where everyone is equal except for the
three things that actually matter. Setup ("flat hierarchy"), twist
("equals, except..."), and a three-beat escalation (salary, title,
blame) that lands the punch on the last word. It is specific to
office life, clear on one reading, and needs no setup beyond the
sentence itself.

## How to run

```sh
python3 main.py
```

Requires Python 3.13 (the version the make.fun grader runs as
`python3 -P -s /bot/main.py`). The program uses only the standard
library, needs no network, and prints the same sentence every run.
It also writes the sentence to `/output/entry.txt` when that
directory is writable, and silently skips the file write otherwise.

## 输出约定

- 程序把笑话打印到 stdout，同时尽力写 `/output/entry.txt`
  （写失败静默跳过、不影响 stdout）。
- 运行方法：`python3 main.py`。
- 笑话共 118 字符（<200），单句。

## Files

- `main.py` — the entrypoint; prints the joke to stdout.
- `LICENSE` — MIT license (required by make.fun for the submission repo).
- `README.md` — this file.

## Submission notes (for later, not done here)

make.fun also requires a public GitHub repo at one commit (created after
the bounty opened) plus the full session transcripts that built the entry.
No repo was created, no account was registered, and nothing was submitted
as part of building this entry.
