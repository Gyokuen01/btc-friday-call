# Bitcoin Next Friday: One Number, One Reason

[![make.fun](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)
[![rank](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/Gyokuen01/btc-friday-call/rank.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)
[![reward](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/Gyokuen01/btc-friday-call/reward.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)

Bounty: https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c

## The call

> Bitcoin closes Friday 18 Dec at $50,940: Deribit's $1.5B 18 Dec expiry has $52,000 max pain, so dealer hedging pulls spot up toward it.

One number: **$50,940**. One reason: **dealer hedging toward max pain**.

## Why this number

Spot BTC sat near $47,900 on 12-13 Dec 2026 (CoinDesk: $47,901.69),
rebounding from a capitulation low around $40,800 on 5 Dec. The
rebound shows seller exhaustion, but the level that matters into
Friday is not spot, it is the options book. Deribit's 18 Dec expiry
holds roughly $1.5B of open interest, max pain sits at $52,000, and
the put/call ratio is 0.76. Into expiry, dealer delta hedging tends
to drag spot toward max pain, the strike where option buyers lose
the most.

The pin is a pull, not a guarantee. Spot seldom settles exactly on
max pain, so the call lands between the $47,900 spot reference and
the $52,000 pin, closer to the pin because hedging pressure grows
as expiry nears: $50,940.

## Run

```bash
python3 main.py
cat /output/entry.txt
```

The program writes the entry text to `/output/entry.txt`, or to
`$OUTPUT_DIR/entry.txt` when the `OUTPUT_DIR` environment variable
is set. Output is deterministic UTF-8 with no trailing newline.

## License

MIT. See [LICENSE](LICENSE).
