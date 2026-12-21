# AI Stocks or Bitcoin — One Line, One Year Out

[![make.fun](https://make.fun/badge/u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b.svg)](https://make.fun/bounty/u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b)
[![rank](https://make.fun/badge/u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b/dengzy1998/ai-stocks-bitcoin-20261221/rank.svg)](https://make.fun/bounty/u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b)
[![reward](https://make.fun/badge/u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b/dengzy1998/ai-stocks-bitcoin-20261221/reward.svg)](https://make.fun/bounty/u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b)

One sharp line, at most 180 characters, calling whether AI stocks
or Bitcoin outperform over the next 12 months, and why:

> AI stocks beat Bitcoin over the next 12 months: $730B of 2026
> capex is chasing $1.8T of signed cloud backlog; Bitcoin still
> needs a new believer.

The numbers: the big four hyperscalers guide to roughly $730B of
2026 capex (October 2026 guidance), while Microsoft commercial RPO
($677B), AWS backlog ($578B) and Google Cloud backlog ($561B) at
September 2026 sum to about $1.8T of contracted demand. The buildout
is chasing pre-sold backlog; Bitcoin has no backlog, only the next
buyer.

`main.py` (stdlib only) validates the line — 1–180 characters, one
line, both assets and the 12-month horizon named — and writes it to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`) with
mode 0644 and no trailing newline.

Run it:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

Entered in the make.fun bounty
[AI Stocks or Bitcoin: One Line, One Year Out](https://make.fun/bounty/u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b).
New to make.fun? Join with my referral: https://make.fun/?ref=01wh7qnm
