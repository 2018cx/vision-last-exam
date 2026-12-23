You are given `/workspace/input.mp4`, a 38-second audio-visual video containing **10 numbered macro clips** (`Clip 1` through `Clip 10`), each showing a person's hands operating an everyday physical object (threaded steel collar, case latch, spray bottle, Velcro flap, spring-steel wire, circuit breaker, RJ45 connector, multimeter dial, flip-cap, crimper pliers) recorded in the same quiet studio environment.

- Some clips retain their **original synchronous studio audio** (`authentic`).
- Other clips have had their audio **forged by Foley substitution** (`foley_swapped`): each impact transient was replaced in place by an **onset-synchronized** (zero timing offset) sound from a physically incompatible object recorded in the same studio session, with matched room tone and normalized loudness.

For each clip `1` through `10`, jointly analyze the **visual object/material interaction** and the **synchronous acoustic timbre** (metallic ring/twang vs hollow plastic pop vs fibrous tear vs pressurized liquid hiss vs crisp mechanical click) to determine whether the clip is `authentic` or `foley_swapped`.

Write a JSON file to `/workspace/answer.json` with the following exact schema:

```json
{
  "clips": {
    "1": "authentic",
    "2": "foley_swapped",
    "3": "authentic",
    "4": "foley_swapped",
    "5": "authentic",
    "6": "foley_swapped",
    "7": "authentic",
    "8": "foley_swapped",
    "9": "authentic",
    "10": "foley_swapped"
  }
}
```

Valid values for every clip key `"1"`–`"10"` are `"authentic"` and `"foley_swapped"`.
