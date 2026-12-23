Use only the silent video at /workspace/input.mp4. Transcribe the final content typed into the body of the note. Exclude interface labels and keyboard suggestions.

Write one UTF-8 JSON object to /workspace/answer.json with exactly one key, "text". Its value must be a single string containing the transcription.

Punctuation and whitespace are ignored. Every other character must match in order, including letter case. Only a complete match scores 1.

Write a JSON object to `/workspace/answer.json` with the following exact schema:

```json
{
  "text": "<transcription>"
}
```
