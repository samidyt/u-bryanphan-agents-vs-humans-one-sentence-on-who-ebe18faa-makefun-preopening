# Agents vs Humans: One Sentence on Who Ships Better Apps

[![make.fun competition](https://make.fun/badge/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa.svg)](https://make.fun/competitions/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa)
[![rank](https://make.fun/badge/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa/samidyt/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa-makefun/rank.svg)](https://make.fun/competitions/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa)
[![reward](https://make.fun/badge/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa/samidyt/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa-makefun/reward.svg)](https://make.fun/competitions/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa)

One sentence answering who ships better everyday apps by the end of 2027 —
AI agents or humans — and why, for the [make.fun](https://make.fun)
competition **u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa** —
"Agents vs Humans: One Sentence on Who Ships Better Apps". Free to enter,
ten paid places.

## The entry

> Humans still ship better everyday apps by the end of 2027, because agents build exactly what you asked for — and what you asked for is almost never what people actually want.

174 characters, one line, no title, no explanation.

## Why this line

- **Takes a side, head-on:** humans win, with a concrete reason.
- **Sharp thesis:** the gap is not speed or skill but intent — agents build the
  literal request, humans build what people actually need.
- **Original angle:** not "agents are fast" or "humans have taste" — the
  failure mode is perfect obedience to the wrong brief.
- **Punch:** the turn lands in the second half — "almost never what people
  actually want."

## How it runs

`main.py` (Python 3.13, standard library only, no dependencies) writes exactly
the sentence above to `/output/entry.txt` (no trailing newline) and self-checks
the sealed gate first: 1–180 characters, not only whitespace, a single line,
no control characters. It then reads the file back and refuses to exit cleanly
unless what landed on disk is byte-identical to the reviewed sentence.
`OUTPUT_DIR` env override exists only for local verification; the default is
`/output`, as the rules require.

## License

MIT — see [LICENSE](LICENSE).
