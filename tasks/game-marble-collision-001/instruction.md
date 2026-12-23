Predict the final surviving marble counts for each of the 8 collision rounds (`Round 1` through `Round 8`) shown in the video. In each round, 5 marbles enter from the left side and 5 marbles enter from the right side of the arena; each clip is truncated shortly after the initial collision before the marbles finish bouncing and settling.

For each round, predict how many marbles from the left side (`left`, integer `0` to `5`) and how many marbles from the right side (`right`, integer `0` to `5`) remain inside the arena once all motion stops.

- Input video: `/workspace/input.mp4`
- Output file: `/workspace/answer.json`

Write a JSON object to `/workspace/answer.json` with the following exact schema:

```json
{
  "rounds": [
    {"left": <int>, "right": <int>},
    {"left": <int>, "right": <int>},
    {"left": <int>, "right": <int>},
    {"left": <int>, "right": <int>},
    {"left": <int>, "right": <int>},
    {"left": <int>, "right": <int>},
    {"left": <int>, "right": <int>},
    {"left": <int>, "right": <int>}
  ]
}
```

Example format:

```json
{
  "rounds": [
    {"left": 3, "right": 2},
    {"left": 4, "right": 4},
    {"left": 2, "right": 5},
    {"left": 5, "right": 3},
    {"left": 1, "right": 4},
    {"left": 3, "right": 3},
    {"left": 4, "right": 2},
    {"left": 2, "right": 3}
  ]
}
```
