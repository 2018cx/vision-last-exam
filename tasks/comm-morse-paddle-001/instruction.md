You are given **14 silent, fixed-camera close-up video clips** (`960×540`, `30 fps`, uniform duration `1.25 s` each, audio removed) showing an amateur radio operator's right hand sending single **International Morse Code** characters on a dual-lever **Iambic Mode B** electronic keyer paddle (~16 WPM; nominal `dit` ≈ 70 ms, `dah` ≈ 190 ms):

- **2 labeled calibration references** in `/workspace/`:
  - `/workspace/ref_S.mp4` — sends the letter **`S`** (`...`, three consecutive `dit`s via the thumb-side paddle).
  - `/workspace/ref_O.mp4` — sends the letter **`O`** (`---`, three consecutive `dah`s via the index-finger paddle).
- **12 blind test clips** in `/workspace/`:
  - `/workspace/clip_01.mp4` through `/workspace/clip_12.mp4`

**Keying Mechanics (Iambic Mode B):**

In **Iambic Mode B** squeeze keying:
1. Pressing only the `dit` paddle generates repeating `dit`s; pressing only the `dah` paddle generates repeating `dah`s.
2. **Squeezing both paddles simultaneously** causes the electronic keyer to automatically alternate elements (`dit-dah-dit-dah...` or `dah-dit-dah-dit...`, starting with whichever paddle made contact first).
3. Upon releasing a **both-paddles squeeze** while an element is sounding, **Mode B memory automatically appends one additional opposite element** after the currently sounding element finishes (e.g., squeezing `dah`-first and releasing during the second element produces `C` = `-.-.` or `K` = `-.-` depending on exact release phase).

Each blind clip contains **exactly one** uppercase English letter (`A`–`Z`) keyed cleanly in isolation. Decode the exact letter sent in each blind clip purely from the subtle finger and paddle deflections.

Write a JSON file to `/workspace/answer.json` with the following exact schema:

```json
{
  "clips": {
    "clip_01": "A",
    "clip_02": "B",
    "clip_03": "C",
    "clip_04": "D",
    "clip_05": "E",
    "clip_06": "F",
    "clip_07": "G",
    "clip_08": "H",
    "clip_09": "I",
    "clip_10": "J",
    "clip_11": "K",
    "clip_12": "L"
  }
}
```

Requirements:

- Every key `clip_01` through `clip_12` must be present and map to a single uppercase ASCII letter (`A`–`Z`).
- Binary pass/fail (`1` or `0`): reward is `1` if and only if **all 12 out of 12** blind clips exactly match the audio-verified ground-truth Morse character.
