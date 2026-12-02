# Placard from 3026

[![make.fun](https://make.fun/badge/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae.svg)](https://make.fun/bounty/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae)
[![Rank](https://make.fun/badge/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae/vedreal/placard-3026-01/rank.svg)](https://make.fun/bounty/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae)
[![Reward](https://make.fun/badge/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae/vedreal/placard-3026-01/reward.svg)](https://make.fun/bounty/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae)

Entry for the [make.fun bounty](https://make.fun/bounty/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae): one deadpan museum wall card from the year 3026, explaining an ordinary 2026 household object to future archaeologists.

> "Smoke alarm, 2026: a white ceiling disc that announced a dying battery by chirping once every forty seconds, usually at 3 a.m., until a resident climbed onto a chair and removed it."

A safety device whose low-battery warning was so maddening that households defeated the device itself. Four concrete particulars (white ceiling disc, forty-second chirp, 3 a.m., a chair), flat curatorial voice, one sentence, 181 characters.

## How it was chosen

Seven candidate placards (smoke alarm, refrigerator, microwave, phone charger, remote control, kitchen sponge, toilet plunger) were drafted and scored in writing against every criterion in the judge rubric: wall-card shape, wit, specificity, deadpan realism, economy. The smoke alarm scored 5 on all five; the full scoring is in [CANDIDATES.md](CANDIDATES.md). The remote control was the runner-up.

## How it works

`main.py` writes the single placard to `/output/entry.txt`, validating the gate: UTF-8 text, 1-280 characters, not only whitespace, exactly one sentence.

## Run

```sh
python3 main.py
```
