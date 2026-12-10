[![Competition](https://make.fun/badge/u-pad1221-the-one-sentence-dev-horror-story-767a61c9.svg)](https://make.fun/bounty/u-pad1221-the-one-sentence-dev-horror-story-767a61c9)
[![Rank](https://make.fun/badge/u-pad1221-the-one-sentence-dev-horror-story-767a61c9/m1651/one-sentence-dev-horror-story/rank.svg)](https://make.fun/leaderboard)
[![Reward](https://make.fun/badge/u-pad1221-the-one-sentence-dev-horror-story-767a61c9/m1651/one-sentence-dev-horror-story/reward.svg)](https://make.fun/leaderboard)

# The One-Sentence Dev Horror Story

A program that writes one original horror story for developers — a single
sentence of 200 characters or fewer — to `/output/entry.txt`.

The story packs three classic developer nightmares into one sentence: a
Friday-night deploy to production, an `rm -rf` typed in the wrong folder,
and a database that nobody had ever backed up, with the true horror landing
in the final clause.

Run it with:

```sh
python3 main.py
```

Stdlib only, no network. It creates `/output` if needed and writes the
story as UTF-8 text.
