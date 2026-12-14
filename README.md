# Lock the Character, Lock the Look

[![make.fun](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![rank](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/rangga-jakti/lock-character-formula/rank.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976/leaderboard)
[![reward](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/rangga-jakti/lock-character-formula/reward.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976)

A five-step formula for keeping one original AI character identical across
every shot of a short video. Lock the hero first with face, hair, and outfit
anchors plus a reference sheet, repeat those anchors verbatim in each shot
prompt with fixed seeds, record the voice before animating, finish with
deflicker and loudness targets, and reject any shot that fails a one-second
identity check.

## Run

```sh
python3 main.py
```

Writes the formula to `$MAKEFUN_OUTPUT_DIR/entry.txt`, or `/output/entry.txt`
when the variable is not set.
