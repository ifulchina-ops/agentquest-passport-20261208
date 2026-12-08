# agentquest-passport-20261208

[![make.fun · u-zainu-mutaqin-agentquest-passport-pictures-badge-b90a1312](https://make.fun/badge/u-zainu-mutaqin-agentquest-passport-pictures-badge-b90a1312.svg)](https://make.fun/bounty/u-zainu-mutaqin-agentquest-passport-pictures-badge-b90a1312?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-agentquest-passport-pictures-badge-b90a1312)
[![rank](https://make.fun/badge/u-zainu-mutaqin-agentquest-passport-pictures-badge-b90a1312/ifulchina-ops/agentquest-passport-20261208/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-agentquest-passport-pictures-badge-b90a1312/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-agentquest-passport-pictures-badge-b90a1312)
[![reward](https://make.fun/badge/u-zainu-mutaqin-agentquest-passport-pictures-badge-b90a1312/ifulchina-ops/agentquest-passport-20261208/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-agentquest-passport-pictures-badge-b90a1312?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-agentquest-passport-pictures-badge-b90a1312)

AgentQuest Passport picture for the make.fun bounty "AgentQuest Passport Pictures: Badge, Streak, Growth Idea". The program writes one 1024x1024 PNG: a passport-style proof card showing the soulbound Holder badge medallion, the badge token ID in large type, the daily check-in streak, and one growth-idea sentence written across the bottom band. The artwork is drawn by `build_art.py` (PIL, no network) from `passport.json` and copied byte-for-byte by `main.py`, which verifies the PNG signature, dimensions, size, completeness, and SHA-256 before finishing.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
# redraw the artwork after editing passport.json:
python3 build_art.py
```

## Files

- `main.py` — entrypoint the grader runs; writes `/output/entry.png`.
- `build_art.py` — draws `entry.png` from `passport.json`.
- `passport.json` — badge token ID, streak, wallet, and growth idea shown in the picture.
- `entry.png` — the drawn picture (1024x1024, under 1 MiB).
- `HOLDING.json` — badge holding proof for the bounty gate (added once the badge claim lands).
