Recover the exact English words written during the video based on the visible motion of the pen barrel and hand.

- Input video: `/workspace/input.mp4`
- Output file: `/workspace/answer.json`

Write a JSON object to `/workspace/answer.json` with the following exact schema:

```json
{
  "text": "<English words>"
}
```

Case, punctuation, and extra whitespace are ignored during evaluation.
