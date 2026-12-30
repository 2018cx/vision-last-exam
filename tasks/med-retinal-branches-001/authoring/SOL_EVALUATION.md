# Vessel tracing errors by photograph and reference tree

GPT-6.1 Sol High assigned 33 to 41 branches to the wrong seed per answer. Even if vessel type were ignored, the tracing errors would still affect 12 to 15 of the 16 photographs. GPT-6.2 Sol High made 10 to 15 seed errors across 4 to 10 photographs per answer.

Each model completed three independent submissions on the same 288 queries at `ae26060` with workspace networking blocked and `web_search = 0`. All six submissions received reward 0. The table separates the errors before applying the all-or-nothing rule.

| Model | Jointly correct / 288 | Seed only wrong | Both wrong | Type only wrong | Photos with seed errors / 16 | Reference trees with seed errors |
|---|---:|---:|---:|---:|---:|---:|
| GPT-6.1 Sol High | 245 | 3 | 38 | 2 | 15 | 30 |
| GPT-6.1 Sol High | 248 | 2 | 34 | 4 | 12 | 23 |
| GPT-6.1 Sol High | 249 | 0 | 33 | 6 | 13 | 25 |
| GPT-6.2 Sol High | 270 | 2 | 13 | 3 | 10 | 13 |
| GPT-6.2 Sol High | 275 | 1 | 10 | 2 | 7 | 10 |
| GPT-6.2 Sol High | 276 | 0 | 10 | 2 | 4 | 6 |

Each query contributes to exactly one of the first four numeric columns. The last two columns count distinct photographs and expert-labeled trees affected by an incorrect seed, including cases where the type was also wrong.

## Which errors recurred?

For each model, we counted how often each query received an incorrect seed across its three answers. GPT-6.1 Sol High missed the seed at least twice on 22 queries and every time on five. The corresponding counts for GPT-6.2 Sol High were seven and two.

In photograph F07, branches `F07Q05` and `F07Q15` both connect to artery `F07S10-A`. All three GPT-6.1 Sol High answers mapped both branches to vein `F07S04-V`. These two errors share a single incorrect tree assignment. Counting distinct affected trees keeps multiple branches from the same tree from inflating the breadth of the error.
