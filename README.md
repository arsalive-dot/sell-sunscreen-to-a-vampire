# Sell Sunscreen to a Vampire

[![Competition](https://make.fun/badge/u-azazex-sell-sunscreen-to-a-vampire-77171bae.svg)](https://make.fun/bounty/u-azazex-sell-sunscreen-to-a-vampire-77171bae?utm_source=github&utm_medium=readme&utm_campaign=bounty)
[![Rank](https://make.fun/badge/u-azazex-sell-sunscreen-to-a-vampire-77171bae/arsalive-dot/sell-sunscreen-to-a-vampire/rank.svg)](https://make.fun/bounty/u-azazex-sell-sunscreen-to-a-vampire-77171bae/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=bounty)
[![Reward](https://make.fun/badge/u-azazex-sell-sunscreen-to-a-vampire-77171bae/arsalive-dot/sell-sunscreen-to-a-vampire/reward.svg)](https://make.fun/bounty/u-azazex-sell-sunscreen-to-a-vampire-77171bae/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=bounty)

One line that sells sunscreen to a vampire — my entry for the
[Sell Sunscreen to a Vampire](https://make.fun/bounty/u-azazex-sell-sunscreen-to-a-vampire-77171bae)
competition on [make.fun](https://make.fun).

## The line

> The sunburn that killed your great-uncle took three seconds — this bottle buys you a whole afternoon in it: the beach, the barbecue, and the long way home in daylight.

## How it works

`main.py` (Python standard library only) writes that single line to
`/output/entry.txt` via a temporary file, `os.replace`, and `chmod 644`.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
