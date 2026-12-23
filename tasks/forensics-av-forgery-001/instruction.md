The video `/workspace/input.mp4` (`640×540`, `30 fps`, `22.4 s`, with `48 kHz` loudness-normalized broadcast speech audio) consists of **8 consecutive studio portrait clips** (`Clip 1` through `Clip 8`) from public broadcasts and interviews of 4 public figures (2 clips per speaker). Each clip is preceded by a `0.6 s` silent title card followed by `2.2 s` of continuous speaking footage:

- `clip_1`: `0.60s – 2.80s`
- `clip_2`: `3.40s – 5.60s`
- `clip_3`: `6.20s – 8.40s`
- `clip_4`: `9.00s – 11.20s`
- `clip_5`: `11.80s – 14.00s`
- `clip_6`: `14.60s – 16.80s`
- `clip_7`: `17.40s – 19.60s`
- `clip_8`: `20.20s – 22.40s`

- Some clips are **authentic** (`authentic`): genuine synchronous studio video and audio.
- The remaining clips are **forged** (`forged`): the audio has been replaced with a different continuous speech segment spoken by the **exact same person** in the **exact same studio recording** (matching voice identity, room acoustics, loudness, and continuous speaking activity, with no repeated sentences across clips).

Because voice identity, studio acoustics, transcript neutrality, and visual quality are identical across authentic and forged clips, classify every clip as either `"authentic"` or `"forged"` by inspecting fine-grained **phoneme-to-viseme lip articulation synchronization** (bilabial closures `/p,b,m/`, labiodental contacts `/f,v/`, vowel rounding, and jaw cadence relative to the speech track).

- Input video (with audio): `/workspace/input.mp4`
- Output file: `/workspace/answer.json`

Write a JSON object to `/workspace/answer.json` with this exact schema:

```json
{
  "clips": {
    "clip_1": "<authentic|forged>",
    "clip_2": "<authentic|forged>",
    "clip_3": "<authentic|forged>",
    "clip_4": "<authentic|forged>",
    "clip_5": "<authentic|forged>",
    "clip_6": "<authentic|forged>",
    "clip_7": "<authentic|forged>",
    "clip_8": "<authentic|forged>"
  }
}
```
