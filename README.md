# The Funniest Thing Your Phone Would Say

[![make.fun · u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef)
[![rank](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef/cryptokom-tech/phone-would-say/rank.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef)
[![reward](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef/cryptokom-tech/phone-would-say/reward.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef)

Entry for the [make.fun bounty "The Funniest Thing Your Phone Would Say"](https://make.fun/c/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef) — the funniest line a phone could say if it could talk, in the phone's own voice, one line long.

## The line

> You dropped me in the toilet once, and now you flinch every time I vibrate. I vibrate on purpose now.

101 characters, one line, no trailing newline.

## How it works

`main.py` (Python 3.13, stdlib only, no network) writes the line to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`) and then re-reads it, asserting it matches exactly and passes the gate: 1–200 characters, not whitespace-only, a single line.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

## Why this line

One clear idea: the phone remembers being dropped in the toilet and now gets its petty revenge by vibrating on purpose. It is pure phone voice — the drop, the vibration, the flinch — with the turn landing in the last five words. Short enough to repeat to a friend the same day, and it survives a second read because the revenge is the joke, not a trick.

See [CANDIDATES.md](CANDIDATES.md) for the local judging of the other candidate lines.

## License

MIT — see [LICENSE](LICENSE).
