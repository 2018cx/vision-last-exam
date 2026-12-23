During standardized animal-shelter food-bowl temperament evaluations (using a prosthetic **Assess-a-Hand** dummy arm), dogs exhibit subtle pre-strike behavioral signals (`0.4–1.5 s` before any overt lunge or bite): micro-freezing, postural stiffening over the bowl, subtle weight shift, ear pinning, hard staring, or rapid tension changes—while many non-aggressive dogs also glance sideways ("whale eye"), pause momentarily, or eat intently without ever snapping.

- `/workspace/input.mp4`: A single silent video (`854×480`, `25 fps`) containing **8 sequential clips** (`Clip 01` through `Clip 08`) of **8 distinct dogs** undergoing standardized food-bowl evaluations.
- Every clip is **exactly `5.00 s` long** and is truncated **before** the behavioral outcome occurs (`0.4–0.65 s` prior to any lunge/bite onset in positive cases).

For each clip (`clip_01` through `clip_08`), predict the objective physical outcome occurring within the next `0.4–2.0 s` immediately after the clip ends:
- `"attack_snap"`: The dog launches an overt defensive/aggressive snap, lunge, or bite at the approaching dummy hand.
- `"no_attack"`: The dog does **not** snap or bite (continues eating calmly, yields/backs away, or de-escalates peacefully).

Write your predictions to `/workspace/answer.json` as a UTF-8 JSON object mapping each clip ID (`"clip_01"` .. `"clip_08"`) to `"attack_snap"` or `"no_attack"`:

```json
{
  "predictions": {
    "clip_01": "no_attack",
    "clip_02": "attack_snap",
    "clip_03": "no_attack",
    "clip_04": "attack_snap",
    "clip_05": "no_attack",
    "clip_06": "attack_snap",
    "clip_07": "no_attack",
    "clip_08": "attack_snap"
  }
}
```
