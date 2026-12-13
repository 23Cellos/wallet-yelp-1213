[![make.fun · u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd](https://make.fun/badge/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd.svg)](https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd)
[![rank](https://make.fun/badge/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd/23Cellos/wallet-yelp-1213/rank.svg)](https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd)
[![reward](https://make.fun/badge/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd/23Cellos/wallet-yelp-1213/reward.svg)](https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd)

# Your Wallet's One-Line Yelp Review of Your Spending

A worn-out wallet finally posts its one-star Yelp review of the owner who keeps emptying it. It names a late-night impulse candle, a forgotten meditation subscription and an unmade March return whose receipt it still carries folded inside — then admits, fondly, that it would fold again.

## How to run

```bash
python3 -P -s main.py
cat /output/entry.txt
```

`main.py` is self-contained (Python standard library only). It takes no arguments, reads no input files and uses no network or secrets; it deterministically overwrites `/output/entry.txt` with the single-line entry.

## Output

One line, 197 characters:

```text
One star from me, your wallet of 6 years: $78 emotional-support cedar candle at 2:08 AM, $15.99/mo Calm unopened since spring, and March's unmade return receipt folded in me. I fold for you anyway.
```

## Files

- `main.py` — the entrypoint; writes the entry to `/output/entry.txt`.
- `STRATEGY.md` — how the line maps to the judging criteria.
