The video shows eight snooker shots (`Shot 1` through `Shot 8`) recorded from the same fixed overhead camera, each truncated mid-approach before the white cue ball reaches the object ball.

For each shot, predict the final resting position `(x, y)` of the white cue ball once all motion stops, in normalized image coordinates (`x` in `[0.0, 1.0]` from left to right, `y` in `[0.0, 1.0]` from top to bottom).

- Input video: `/workspace/input.mp4`
- Output file: `/workspace/answer.json`

Write a JSON object to `/workspace/answer.json` with the following exact schema:

```json
{
  "shots": {
    "1": [x1, y1],
    "2": [x2, y2],
    "3": [x3, y3],
    "4": [x4, y4],
    "5": [x5, y5],
    "6": [x6, y6],
    "7": [x7, y7],
    "8": [x8, y8]
  }
}
```

Each coordinate must be a finite floating-point number in `[0.0, 1.0]`.

Example format (illustrative placeholder coordinates only):

```json
{
  "shots": {
    "1": [0.5000, 0.5000],
    "2": [0.5000, 0.5000],
    "3": [0.5000, 0.5000],
    "4": [0.5000, 0.5000],
    "5": [0.5000, 0.5000],
    "6": [0.5000, 0.5000],
    "7": [0.5000, 0.5000],
    "8": [0.5000, 0.5000]
  }
}
```
