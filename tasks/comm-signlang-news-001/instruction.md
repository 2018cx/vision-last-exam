Translate the continuous Chinese Sign Language (CSL) message signed in the silent broadcast video into Chinese text.

- Input video: `/workspace/input.mp4`
- Output file: `/workspace/answer.json`

Write a JSON object to `/workspace/answer.json` with the following exact schema:

```json
{
  "text": "<Simplified Chinese text>"
}
```

Punctuation and whitespace are ignored during evaluation.
