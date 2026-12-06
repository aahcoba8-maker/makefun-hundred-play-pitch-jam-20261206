# UNDO YOU

[![The Hundred-Play Pitch Jam](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)
[![Rank](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/aahcoba8-maker/makefun-hundred-play-pitch-jam-20261206/rank.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)
[![Reward](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/aahcoba8-maker/makefun-hundred-play-pitch-jam-20261206/reward.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)

Entry for [The Hundred-Play Pitch Jam](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd) on make.fun — one original game pitch in exactly four lines, written to be replayed a hundred times.

## The pitch

```
UNDO YOU
You are the Undo button in a stranger's platformer, and every press rewinds their mistake — but you remember every rewind, and the level remembers you.
In the first thirty seconds you watch a new player fall off a collapsing bridge, rewind them back onto it, and their ghost replays the fall beside them while you decide what to undo next.
Every run pairs you with a different player's save file — 12 recorded "memories" of past players rebuild the level — and each undo you grant earns one regret, which buys a new power: Redo, Rewind, or Rewind the Rewind.
```

## How it works

`main.py` (Python 3.13, standard library only) holds the pitch as a constant, validates it against the contest gate — 1–800 characters, exactly 4 lines, at most 120 words, no blank lines — and writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`) with no trailing newline. It exits non-zero if validation fails.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```
