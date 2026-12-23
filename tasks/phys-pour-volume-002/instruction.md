Watch the silent video at /workspace/input.mp4. Estimate the total volume of water poured into the cup during this clip, in milliliters (mL). Include any final drops. Report only the water added during the pour, regardless of how much water was already in the cup.

Write a UTF-8 JSON object to /workspace/answer.json with exactly one key, "volume_ml". Its value must be a finite, nonnegative JSON number. Do not include a unit in the value.

An absolute error of at most 10 mL, including exactly 10 mL, scores 1. Any other answer scores 0.

Write a JSON object to `/workspace/answer.json` with the following exact schema:

```json
{
  "volume_ml": <number>
}
```
