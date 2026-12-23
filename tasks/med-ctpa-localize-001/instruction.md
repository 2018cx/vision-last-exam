Review the entire silent video at /workspace/input.mp4. Find pulmonary arterial filling defects in the displayed field. Use only this video. Contrast-filled vessels appear bright. Trace their course across adjacent slices to distinguish a darker region inside a vessel from a branching gap, an airway or tissue outside it.

Determine which video frames show a suspected defect and where it is in each such frame. Give one representative point in the darker lumen per positive frame. If several are visible, use the clearest one. Follow its position when it moves. Omit frames with no visible target. A displayed slice may persist for several frames. Do not infer a disease name or count independent lesions.

Write a UTF-8 JSON object with only the key "detections" to /workspace/answer.json. Its value is an array of nonoverlapping runs in increasing order. Each run is [first_frame, last_frame, x, y] with four integers. Frame indices are zero-based, inclusive, in decoded presentation order. Both indices may be equal. A point applies to every frame in that run. Start another run when the location changes. Use video frames, not CT slice numbers or seconds. Use the original pixel grid, top left (0, 0), x rightward and y downward. Use an empty array if nothing is visible.

Evaluation gives each distinct slice equal total weight and scores both temporal coverage and spatial accuracy. Repeated frames do not give extra weight to a slice. Marking unrelated frames or missing visible regions reduces agreement. A pass requires coverage of the hidden educator references and a slice-weighted localization F1 of at least 0.80.

Write a JSON object to `/workspace/answer.json` with the following exact schema:

```json
{
  "detections": [
    [<start_frame>, <end_frame>, <x>, <y>]
  ]
}
```
