Use the video and synchronized audio at /workspace/input.mp4. After the final shake, once the covered tray has come to rest, how many pips are on the upper face of each die?

Write one UTF-8 JSON object to /workspace/answer.json. Use exactly one key, "faces", with an array of JSON integers from 1 to 6. Include one number per die and keep repeated values. Order does not matter. Only a complete match scores 1.

Write a JSON object to `/workspace/answer.json` with the following exact schema:

```json
{
  "faces": [<int>, ...]
}
```
