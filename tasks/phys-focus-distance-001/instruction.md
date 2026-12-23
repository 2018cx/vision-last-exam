Use the full silent video at /workspace/input.mp4. The camera changes focus across three colored objects resting on the table. Estimate the horizontal distance in centimeters from the camera lens to the nearest point of each object.

Measure in the horizontal plane. Project the lens and the object onto the tabletop, then find the shortest distance from the lens projection to the object's projected outline. Exclude the vertical height difference.

Write a single UTF-8 JSON object to /workspace/answer.json with exactly these keys.

- "sky_blue_cm" for the sky-blue object in the foreground
- "dark_blue_cm" for the dark-blue object on the right
- "purple_cm" for the purple object on the left

Each value must be a finite nonnegative JSON number in centimeters. The score is 1 only if every absolute error is at most 0.3 cm. Decimal values are allowed.

Write a JSON object to `/workspace/answer.json` with the following exact schema:

```json
{
  "sky_blue_cm": <number>,
  "dark_blue_cm": <number>,
  "purple_cm": <number>
}
```
