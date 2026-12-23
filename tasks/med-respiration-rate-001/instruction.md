Estimate the breathing rate of the seated person in the silent, front-facing video `/workspace/input.mp4` (60 seconds, 30 fps).

Count each visible respiratory rise of the upper chest followed by its fall once. Use the face and shoulder motion as supporting cues. Count a single breath only once even when several regions move together. Exclude unrelated posture changes. For a cycle near an endpoint, count it if its inspiratory peak occurs in the clip, including the start and excluding the end.

The duration is exactly one minute, so the breath count equals the rate in breaths per minute. Use only the supplied video. Do not look up the source.

Write a single JSON object to `/workspace/answer.json` with exactly one key, `breaths`, and a nonnegative integer value. The score is 1 for the exact reference count and 0 otherwise.

Write a JSON object to `/workspace/answer.json` with the following exact schema:

```json
{
  "breaths": <int>
}
```
