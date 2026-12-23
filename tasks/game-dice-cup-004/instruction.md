Use the video and synchronized audio at /workspace/input.mp4. The tray contains more than one type of die. Each type may occur more than once. Group the dice by the color of their bodies, ignoring the color of the pips. After the final shake, once the covered tray has come to rest, how many pips are on the upper face of each die in each group?

Write one UTF-8 JSON object to /workspace/answer.json. Use exactly two keys, "light" for light-bodied dice and "dark" for dark-bodied dice. Each value must be an array of JSON integers from 1 to 6. Give one number per die and keep repeated values. Order within each group does not matter. Both groups must match in full to score 1.

Write a JSON object to `/workspace/answer.json` with the following exact schema:

```json
{
  "light": [<int>, ...],
  "dark": [<int>, ...]
}
```
