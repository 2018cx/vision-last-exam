You are given a building-inspection audio-visual compilation (`/workspace/input.mp4`, resolution `960 × 380`, 30 fps, 48 kHz RMS-normalized audio) containing **10 short tapping-test clips** (`Clip 1` through `Clip 10`) performed on unmarked ceramic floor and patio tiles using three different contact implements (metal coin, stone/pebble, and hand knuckle).

Visually, intact solid tiles and debonded hollow ("drummy") tiles are indistinguishable ceramic surfaces with no cracks or markings. Acoustically, the raw spectral centroid and low-to-high frequency energy ratio depend strongly on **both** the tapping implement/substrate shown in the video **and** whether an air void exists beneath the tile (for example, a coin strike on a hollow tile rings at a much higher raw frequency than a knuckle knock on a solid tile).

For each of the **10 clips** below, jointly inspect the tapping implement/tile surface in the video and the contact-impulse acoustic resonance to classify the tapped tile as either `"solid"` (fully bonded mortar bed) or `"hollow"` (debonded/drummy air void underneath):

| Clip ID | Active Inspection Window |
|---|---|
| Clip 1 | `0.90 s – 2.30 s` |
| Clip 2 | `3.20 s – 4.60 s` |
| Clip 3 | `5.50 s – 6.90 s` |
| Clip 4 | `7.80 s – 9.20 s` |
| Clip 5 | `10.10 s – 11.50 s` |
| Clip 6 | `12.40 s – 13.80 s` |
| Clip 7 | `14.70 s – 16.10 s` |
| Clip 8 | `17.00 s – 18.40 s` |
| Clip 9 | `19.30 s – 20.70 s` |
| Clip 10 | `21.60 s – 23.00 s` |

Write your final answer to `/workspace/answer.json` using the exact JSON schema below:

```json
{
  "clips": [
    {"clip_id": 1, "condition": "hollow"},
    {"clip_id": 2, "condition": "solid"}
  ]
}
```

Provide all 10 entries (`clip_id` 1 through 10), each with `"condition"` equal to `"solid"` or `"hollow"`.

Requirements:
- Exact match across all **10 / 10** clips is required for `reward = 1.0`; any error yields `reward = 0.0`.
