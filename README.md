# wallet-v3-makefun

[![Bounty](https://make.fun/badge/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22.svg)](https://make.fun/competitions/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22)
[![Rank](https://make.fun/badge/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22/israeladewumi/wallet-v3-makefun/rank.svg)](https://make.fun/competitions/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22)
[![Reward](https://make.fun/badge/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22/israeladewumi/wallet-v3-makefun/reward.svg)](https://make.fun/competitions/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22)

A make.fun bounty entry: the honest thing your wallet would
say the day after payday, in its own voice, naming the exact
bills and purchases that emptied it. Fourteen fresh
candidates were scored criterion by criterion against the two
prior entries; this line beat both the proven debit-list entry
and the collapsed loyalty-card entry on the dev set and again
in a held-out reversed-order re-grade, so the swap gate passed.

## The line

> Friday my seams strained over $2,140; by Saturday you'd paid $975 rent, lent Priya $130 'till payday', let a $24.99 meditation app auto-renew, and bought $86 sneakers to celebrate your discipline.

196 characters, single line, plain ASCII.

## Why it works

- It returns to the shape the judge rewarded: exact named
  debits, a named person with a repayment promise, and a
  final ironic treat celebrating money discipline.
- A fourth debit, the forgotten auto-renewing meditation
  app, adds a second smaller irony and five exact amounts
  in total.
- The voice is physical and comes from inside the wallet:
  seams straining over the payday cash, rather than a narrator
  merely reporting amounts.
- Weakest leg, honestly: the shape echoes the earlier
  entry, so it competes as a stronger instance of a
  recognisable shape rather than a fresh mechanism.

## Run

```bash
python3 main.py
cat /output/entry.txt
```

## Licence

MIT. See [LICENSE](LICENSE).
