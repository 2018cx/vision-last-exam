You are given a forensic physical-authentication video with synchronized 48 kHz RMS-normalized audio (`/workspace/input.mp4`, `854 × 480`, 30 fps) containing **8 shuffled coin ping tests** (`Coin 1` through `Coin 8`) performed on visually similar round silver-colored bullion/dollar coins balanced on a fingertip and struck on the rim.

Visually, modern counterfeit base-metal/clad bullion replicas closely mimic authentic 90% and 99.9% silver coins, and raw peak frequency varies widely across authentic alloys and counterfeit compositions alike. Distinguishing authentic silver from counterfeit alloy requires inspecting both the fingertip balance/strike release in video (ensuring free-boundary resonance without finger damping) and the physical acoustic modal Q-factor / sustained pure harmonic ring-down signature after impact.

For each of the **8 coin tests** below, classify the tested coin as either `"authentic"` (genuine silver coin) or `"counterfeit"` (base-metal fake):

| Coin ID | Active Ping Window |
|---|---|
| Coin 1 | `0.85 s – 2.45 s` |
| Coin 2 | `3.30 s – 4.90 s` |
| Coin 3 | `5.75 s – 7.35 s` |
| Coin 4 | `8.20 s – 9.80 s` |
| Coin 5 | `10.65 s – 12.25 s` |
| Coin 6 | `13.10 s – 14.70 s` |
| Coin 7 | `15.55 s – 17.15 s` |
| Coin 8 | `18.00 s – 19.60 s` |

Write your final answer to `/workspace/answer.json` using the exact JSON schema below:

```json
{
  "coins": [
    {"coin_id": 1, "verdict": "counterfeit"},
    {"coin_id": 2, "verdict": "authentic"}
  ]
}
```

Provide all 8 entries (`coin_id` 1 through 8), each with `"verdict"` equal to `"authentic"` or `"counterfeit"`.

Requirements:
- Exact match across all **8 / 8** coins is required for `reward = 1.0`; any error yields `reward = 0.0`.
