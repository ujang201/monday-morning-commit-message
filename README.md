# The Monday Morning Commit Message

[![Bounty](https://make.fun/badge/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59.svg)](https://make.fun/bounty/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59)
[![Rank](https://make.fun/badge/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59/ujang201/monday-morning-commit-message/rank.svg)](https://make.fun/bounty/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59)
[![Reward](https://make.fun/badge/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59/ujang201/monday-morning-commit-message/reward.svg)](https://make.fun/bounty/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59)

A single-sentence git commit message explaining why production broke on
Monday morning — the funniest line wins, judged pairwise against the
published brief: commit-message voice first, then a real laugh through
surprise or reversal, plausibility, speed, and freshness.

The entry:

> fix: prod survived the whole weekend, then died the second someone opened the dashboard on Monday morning

## Run it

```sh
python3 main.py
```

This writes the line to `entry.txt` in the output directory
(`MAKEFUN_OUTPUT_DIR`, default `/output`). The entry is 105 characters,
inside the 1–200 character limit. Standard library only, no network,
deterministic: the same bytes on every run.

## Files

- `main.py` — holds the commit-message line and writes `entry.txt`
- `prompt.txt` — what the entry is and how it was built

---

Built for the [Monday Morning Commit Message bounty on make.fun](https://make.fun/bounty/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59).
Try make.fun yourself: https://make.fun/r/wfjv7kgb
