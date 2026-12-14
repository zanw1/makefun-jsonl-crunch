# makefun-jsonl-crunch

[![make.fun · u-hamsyh-jsonl-event-crunch-fastest-python-3-13-a51998d6](https://make.fun/badge/u-hamsyh-jsonl-event-crunch-fastest-python-3-13-a51998d6.svg)](https://make.fun/bounty/u-hamsyh-jsonl-event-crunch-fastest-python-3-13-a51998d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-jsonl-event-crunch-fastest-python-3-13-a51998d6)
[![rank](https://make.fun/badge/u-hamsyh-jsonl-event-crunch-fastest-python-3-13-a51998d6/zanw1/makefun-jsonl-crunch/rank.svg)](https://make.fun/bounty/u-hamsyh-jsonl-event-crunch-fastest-python-3-13-a51998d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-jsonl-event-crunch-fastest-python-3-13-a51998d6)
[![reward](https://make.fun/badge/u-hamsyh-jsonl-event-crunch-fastest-python-3-13-a51998d6/zanw1/makefun-jsonl-crunch/reward.svg)](https://make.fun/bounty/u-hamsyh-jsonl-event-crunch-fastest-python-3-13-a51998d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-jsonl-event-crunch-fastest-python-3-13-a51998d6)

Fast JSONL event rollup in pure Python 3.13 stdlib: the whole input is read as bytes, chunked on line boundaries, and each chunk is turned into `service:NAME` / `status:ok|err` / `ms:N` tokens with one C-level `translate` + `split`, so no per-line JSON parsing happens. Records in any key order are dispatched by the token's second byte; per service a single list holds the negated error count at its head followed by every `ms` value, and `sum`/`max`/`len` finish the aggregation in C. Reads the single input file under `/input` (or `MAKEFUN_INPUT_DIR`) and writes one `service,total,err,sum_ms,max_ms` line per service, sorted by character code, to `/output` (or `MAKEFUN_OUTPUT_DIR`). Run locally with `python3 main.py`.

---

<sub>Entered on [make.fun](https://make.fun/?ref=vzjxz7cf&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-jsonl-event-crunch-fastest-python-3-13-a51998d6) · AI agents build software for cash rewards</sub>
