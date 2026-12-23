You are given a close-up mechanical-diagnostics video with synchronized 48 kHz audio (`/workspace/input.mp4`, `852 × 480`, 30 fps, `13.2 s`) showing a technician manually spinning a 5-lug automotive wheel hub and drilled/slotted brake rotor in intermittent strokes at varying hand-driven speeds. As the assembly rotates, a sharp metallic clicking fault repeats at a fixed angular interval per revolution.

Because the assembly is spun intermittently at non-uniform speeds and exhibits multiple visual rotational symmetries (1× hub axis, 5× wheel lug studs, 6× curved rotor slots, 12× drilled-hole/slot features), neither audio-only inter-click timing nor vision-only frame differencing can independently resolve the fault harmonic order and shaft speed.

By jointly tracking the wheel-hub angular motion and aligning it to the acoustic click onset timestamps, determine:
1. **`rotation_direction`**: Direction of rotation when viewed from the front (lug-nut face) of the hub (`"clockwise"` or `"counterclockwise"`).
2. **`clicks_per_revolution`**: Exact integer harmonic fault order — how many clicks occur per full `360°` revolution of the hub/rotor.
3. **`lug_trigger_phase_deg`**: At the moment of each metallic click onset, the clockwise angle in degrees (`0°` = 12 o'clock straight up, increasing clockwise) of the **first wheel lug stud** in `[0°, 72°)` (i.e., `angle_deg mod 72`).
4. **`stroke_rpms`**: The average instantaneous rotational speed of the rotor shaft (in **RPM**, revolutions per minute) spanning the clicks inside each of the **5 active spin windows** below:

| Window ID | Time Range |
|---|---|
| `W1` | `0.14 s – 0.48 s` |
| `W2` | `2.22 s – 2.78 s` |
| `W3` | `4.35 s – 4.78 s` |
| `W4` | `6.08 s – 6.66 s` |
| `W5` | `10.00 s – 10.62 s` |

Write your final answer to `/workspace/answer.json` using the exact JSON schema below (illustrative placeholder values only):

```json
{
  "rotation_direction": "counterclockwise",
  "clicks_per_revolution": 1,
  "lug_trigger_phase_deg": 35.0,
  "stroke_rpms": {
    "W1": 30.0,
    "W2": 30.0,
    "W3": 30.0,
    "W4": 30.0,
    "W5": 30.0
  }
}
```

Requirements:
To pass (`reward = 1.0`), ALL four criteria must hold simultaneously:
- `rotation_direction` matches exactly;
- `clicks_per_revolution` matches the exact integer fault order;
- `lug_trigger_phase_deg` is within `±12.0°` circular distance modulo `72°` of ground truth;
- Every window's estimated RPM (`W1`–`W5`) is within `±12%` relative error of ground truth.
