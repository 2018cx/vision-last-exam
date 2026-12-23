You are given an industrial GMAW (MIG) welding inspection video with synchronized 48 kHz RMS-normalized audio (`/workspace/input.mp4`, `760 × 400`, 30 fps) containing **8 shuffled live welding arc clips** (`Weld 1` through `Weld 8`) recorded through a dark welding filter at constant wire-feed speed (`~375 ipm / ~172–180 A`) on mild steel. The digital welder voltage/amperage readout has been cropped out completely.

Each clip operates in one of **three instrumented arc-voltage regimes**:
- `"too_high_voltage"` (`~25.2–25.5 V`): excessively high voltage — tall/wide diffuse globular-spray arc cone, hiss/irregular long-arc crackling with minimal stubbing;
- `"optimal_voltage"` (`~20.7–21.0 V`): recommended short-circuit transfer voltage — compact steady arc plasma with uniform, dense, rhythmic high-rate short-circuit crackling ("steady frying bacon" acoustic texture);
- `"too_low_voltage"` (`~16.7 V`): excessively low voltage — wire stubbing into the puddle, violent sporadic popping/banging transients, and long bright radial spatter streaks ejecting across the frame.

By jointly analyzing the arc plasma geometry/spatter ejections and the temporal regularity & acoustic transient spectrum of each weld, classify all **8 clips** into `"too_high_voltage"`, `"optimal_voltage"`, or `"too_low_voltage"`:

| Weld ID | Active Arc Window |
|---|---|
| Weld 1 | `0.85 s – 3.05 s` |
| Weld 2 | `3.90 s – 6.10 s` |
| Weld 3 | `6.95 s – 9.15 s` |
| Weld 4 | `10.00 s – 12.20 s` |
| Weld 5 | `13.05 s – 15.25 s` |
| Weld 6 | `16.10 s – 18.30 s` |
| Weld 7 | `19.15 s – 21.35 s` |
| Weld 8 | `22.20 s – 24.40 s` |

Write your final answer to `/workspace/answer.json` using the exact JSON schema below:

```json
{
  "welds": [
    {"weld_id": 1, "regime": "too_low_voltage"},
    {"weld_id": 2, "regime": "too_high_voltage"}
  ]
}
```

Provide all 8 entries (`weld_id` 1 through 8), each with `"regime"` equal to `"too_high_voltage"`, `"optimal_voltage"`, or `"too_low_voltage"`.

Requirements:
- Exact match across all **8 / 8** welding clips is required for `reward = 1.0` (`1 / 6,561` chance); otherwise `reward = 0.0`.
