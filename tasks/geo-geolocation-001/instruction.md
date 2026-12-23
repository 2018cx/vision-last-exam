Use the full silent video at `/workspace/input.mp4` to estimate where the camera was at the start of the clip. Give one point in the parking area from which the video was recorded. Use only the supplied video.

Write a single UTF-8 JSON object to `/workspace/answer.json` (at most 8 KiB) with exactly two fields:

- `latitude` — a finite JSON number from -90 to 90.
- `longitude` — a finite JSON number from -180 to 180.

Use WGS84 decimal degrees. North and east are positive. Do not include place names, explanations, or alternative points.

The score is 1 if the point lies inside or on the boundary of the reference parking area, including its internal aisles. The exact parking space is not required. All other answers score 0.

Write a JSON object to `/workspace/answer.json` with the following exact schema:

```json
{
  "latitude": <float>,
  "longitude": <float>
}
```
