Use only the video and its synchronized audio at /workspace/input.mp4. How many balls were in the balloon at the beginning? Account for all of them by where they ended up.

Write one UTF-8 JSON object to /workspace/answer.json with exactly two keys.

- "count" is the initial number of balls.
- "groups" is an array. Include one object per distinct final destination, with exactly the keys "where" and "count". For "where", give the simple English name of the immediate destination, without adjectives or an explanation. For "count", give the number of balls there.

Use JSON integers. Include only nonempty groups and list each destination once. Order does not matter. The initial count, every destination and each associated count must be correct to score 1.

Write a JSON object to `/workspace/answer.json` with the following exact schema:

```json
{
  "count": <int>,
  "groups": [
    {"where": "<destination>", "count": <int>}
  ]
}
```
