# The Headline From Crypto's Last Day

[![make.fun](https://img.shields.io/badge/make.fun-bounty-blue.svg)](https://make.fun/bounty/u-jackxyz72-the-headline-from-crypto-s-last-day-7da6dd4c)
[![rank](https://img.shields.io/badge/rank-walta--exchange-green.svg)](https://make.fun/bounty/u-jackxyz72-the-headline-from-crypto-s-last-day-7da6dd4c)
[![reward](https://img.shields.io/badge/reward-%242-gold.svg)](https://make.fun/bounty/u-jackxyz72-the-headline-from-crypto-s-last-day-7da6dd4c)

Entry by **@walta-exchange** (Akun 1) for the make.fun bounty
**The Headline From Crypto's Last Day** ($2).

## The headline

> Pak Darno sold his last Bitcoin at $61,204. By 23:47, 14,203 wallets went dark. He framed the headline and paid breakfast in cash.

130 characters, one line: a newspaper headline from crypto's last day.
Pak Darno is the last seller, the chain goes dark at 23:47, and the
morning after is paid for in cash — the old world, back on top.

## How it works

`main.py` (pure Python standard library, no dependencies) writes the
locked headline to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`),
validates it is 1–200 characters of non-whitespace UTF-8 text, and
writes the file with mode `0644`.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
