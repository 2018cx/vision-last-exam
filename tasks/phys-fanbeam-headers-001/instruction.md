# Register X-ray readouts across two fan-beam scans

Two scans of the same rotating specimen were recorded at different angular resolutions. Recover the starting detector channel and angular encoder index of each dense-scan readout using the sparse scan.

## Instrument

The source and flat line detector are fixed. The specimen turns through 360 degrees. The detector has 2296 channels across 114.8 mm. The nominal focus-to-detector and focus-to-rotation-axis distances are 300 mm and 110 mm. The central ray can miss the detector midpoint by several channels. The scans share a nominal angular origin and rotation direction. Expect differences in gain, noise and alignment between acquisitions.

## Measurements

All files under `/workspace/assets/` are single-channel 16-bit PNGs of native transmitted counts. Columns run in increasing detector order and rows in acquisition order. Indices are zero-based.

- `reference.png` contains all channels of the 120-projection scan. The angular increment is 3 degrees.
- `A01.png` through `A48.png` come from the first half of the 1200-projection dense scan. `B01.png` through `B48.png` come from its second half. Each exposure advances the specimen by 0.3 degrees. The windows were sampled independently in each half. File order is arbitrary.

Each dense window contains 88 consecutive detector channels across 24 successive exposures. Windows are disjoint but may share a starting channel or a starting exposure. The start of a window is its upper-left sample. Channel starts are multiples of three from 324 through 1896. Exposure starts are multiples of two from 72 through 528 for A and from 672 through 1128 for B. All endpoints are inclusive.

## Deliverable

Write `/workspace/answer.json` as a single UTF-8 JSON object keyed by all 96 unknown filename stems. Each value must be an array of two JSON integers [starting detector channel, starting dense encoder index]. Do not include duplicate keys, extra fields or commentary. Reward is 1 if all coordinates match the original acquisition exactly and 0 otherwise.
