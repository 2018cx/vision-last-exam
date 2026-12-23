You are given a silent polariscope laboratory video (`/workspace/input.mp4`, `800 × 360`, 30 fps) containing **8 shuffled macro video samples** (`Sample 1` through `Sample 8`) of the exact same V-notched transparent polycarbonate bending specimen observed under crossed polarizers at **8 strictly increasing applied bending loads**.

Because birefringent optical retardation $\delta \propto (\sigma_1 - \sigma_2) h$ cycles periodically through the Michel-Lévy rainbow color sequence (zero-order dark -> first-order yellow/magenta/blue -> second-order -> third-order -> higher-order washed pink/green bands), global image brightness, mean saturation, and average hue are non-monotonic with applied load. Accurate ordering requires counting isochromatic fringe orders radiating outward from the V-notch stress concentration and tracking fringe spacing compression across the beam depth.

Sort all **8 samples** (`1` through `8`) in strictly **ascending order of applied bending load** (from lowest stress/load first to highest stress/load last):

| Sample ID | Video Window |
|---|---|
| Sample 1 | `0.80 s – 1.70 s` |
| Sample 2 | `2.50 s – 3.40 s` |
| Sample 3 | `4.20 s – 5.10 s` |
| Sample 4 | `5.90 s – 6.80 s` |
| Sample 5 | `7.60 s – 8.50 s` |
| Sample 6 | `9.30 s – 10.20 s` |
| Sample 7 | `11.00 s – 11.90 s` |
| Sample 8 | `12.70 s – 13.60 s` |

Write your final answer to `/workspace/answer.json` using the exact JSON schema below (illustrative placeholder example only):

```json
{
  "ascending_load_order": [1, 2, 3, 4, 5, 6, 7, 8]
}
```

Provide a permutation of integers `1` through `8`, ordered from lowest applied load to highest applied load.

Requirements:
- Exact permutation match across all **8 / 8** positions is required for `reward = 1.0` (`1 / 40,320` chance); otherwise `reward = 0.0`.
