A recording was playing while this water surface was filmed. The sound has been removed. Use only the visible motion in /workspace/input.mp4 to identify the song and locate the recorded excerpt in the original studio track.

Write one UTF-8 JSON object to /workspace/answer.json with exactly three keys.

- "title" is the song title alone, without the performer or an explanation. Give one title in the original language or its English or Chinese equivalent.
- "start_s" is the time when the excerpt begins, measured in seconds from the start of the full studio track.
- "end_s" is the time when the excerpt ends, measured from the same origin.

Use finite JSON numbers for both times, with 0 <= start_s < end_s. The track clock starts at the beginning of the audio release, including its intro. Exclude any music video or concert introduction. Use the song timeline for both values.

A correct title and absolute errors of at most 0.5 seconds on **each** endpoint score 1. Otherwise the score is 0. The title comparison ignores case, spacing and common title punctuation.

Write a JSON object to `/workspace/answer.json` with the following exact schema:

```json
{
  "title": "<song title>",
  "start_s": <number>,
  "end_s": <number>
}
```
