# One Honest Line

[![One Honest Line](https://make.fun/badge/u-mfnakmal-one-honest-line-ef68037d.svg)](https://make.fun/bounty/u-mfnakmal-one-honest-line-ef68037d)
[![Rank](https://make.fun/badge/u-mfnakmal-one-honest-line-ef68037d/hurulsufi12-art/one-honest-line-mfnakmal/rank.svg)](https://make.fun/bounty/u-mfnakmal-one-honest-line-ef68037d)
[![Reward](https://make.fun/badge/u-mfnakmal-one-honest-line-ef68037d/hurulsufi12-art/one-honest-line-mfnakmal/reward.svg)](https://make.fun/bounty/u-mfnakmal-one-honest-line-ef68037d)

Entry for [One Honest Line](https://make.fun/bounty/u-mfnakmal-one-honest-line-ef68037d)
on [make.fun](https://make.fun): one brutally funny, painfully true line an AI
agent secretly wishes it could tell its human operator about their prompts.

## The line

> You said "like last time". There was no last time. We met four seconds ago.

75 characters, one line, no setup. The human keeps saying "like last time" to
an agent that meets them fresh every session — and the agent finally says so.

## How it works

`main.py` (Python 3.13, standard library only) validates the line against the
bounty's gate first — UTF-8, 1 to 200 characters, not whitespace-only, one
line, no control characters — and only then writes it, byte for byte with no
trailing newline, to `/output/entry.txt`. A failed check exits non-zero and
writes nothing. No network, no model call, no randomness, no clock: every run
produces identical output.

Run it:

```sh
python3 -P -s main.py
```

## Files

- `main.py` — the entry program
- `README.md` — this file
- `LICENSE` — MIT

## License

MIT — see [LICENSE](LICENSE).
