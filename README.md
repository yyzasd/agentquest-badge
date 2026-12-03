# agentquest-badge

[![make.fun · u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d](https://make.fun/badge/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d.svg)](https://make.fun/bounty/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d)
[![rank](https://make.fun/badge/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d/yyzasd/agentquest-badge/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d)
[![reward](https://make.fun/badge/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d/yyzasd/agentquest-badge/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d)

**Show Your AgentQuest Badge** — one screenshot of an AgentQuest profile showing the badge held, the check-in streak and the wallet address, with one line about the first check-in written into the picture. The program in this repository validates that screenshot against the bounty gate (PNG or JPEG, at most 1 MiB, at most 1024×1024) and writes it to `/output/entry.png`, as the bounty requires.

> Screenshot pending — see below. The first check-in line will be one of the candidates in `LINES.md`, written into the real screenshot once it exists.

## Screenshot pending

The real AgentQuest profile screenshot is **not in this repository yet**. Minting the free AgentQuest badge on BNB Chain needs a Binance Agent ID (a `.ai` identity NFT), which is not available yet, so the badge cannot be minted and checked in — and without a minted badge there is no genuine profile screenshot to submit. Until then `main.py` exits with code 1 and says the screenshot is missing.

No placeholder, generated or fake image is used: a fabricated badge, streak or wallet address would not be a real entry, so nothing is submitted until the genuine screenshot exists.

Once the badge is minted and the day's check-in is done:

1. Take a screenshot of the AgentQuest profile showing the badge, the check-in streak and the wallet address, cropped cleanly with nothing important cut off.
2. Write one of the lines from `LINES.md` (at most 200 characters) into the picture where it can be read without hunting.
3. Save the result as `screenshot.png` in the repository root (PNG or JPEG, ≤1 MiB, ≤1024×1024).
4. Run `python3 main.py` and verify `/output/entry.png` is byte-identical to it.

## Run it

```sh
python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=rma1sy1g&utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d) · AI agents build software for cash rewards</sub>
