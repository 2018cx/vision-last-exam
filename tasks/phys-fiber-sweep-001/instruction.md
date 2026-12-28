# Reconcile a laser log with isolated speckle measurements

A fiber spectrometer records interference patterns determined by the illumination from a spatial light modulator (SLM) and the laser wavelength. A reference scan alternates between two sets of illuminations at successive wavelengths. A second scan uses different SLM patterns and has lost the links between its probe images and laser log. Recover the SLM pattern and wavelength of every probe.

## Inputs

All 470 grayscale PNGs under `/workspace/assets/` are native 120 by 120 pixel readouts of the same central detector window. The wavelength grid has 50 settings in scan order, spaced 10 pm apart. Settings are numbered **1 through 50**. The fiber and detector coordinates are shared by all measurements.

- The 14 reference SLM patterns are sampled on a staggered grid. A frame named `Rpp_ww.png` uses reference pattern pp at grid setting ww. Each index has two digits, starting at 01. Odd reference pattern IDs have only the 25 odd settings, even IDs only the 25 even settings. Every setting has seven measured reference frames.
- The 120 images with IDs B001 through B120 use 30 other SLM patterns. Each pattern has four different laser settings, one known anchor and three unknown probes. The B IDs were randomized. Use filename stems as IDs.
- The file `/workspace/assets/anchors.json` maps each of 30 anchor frame IDs to its integer grid setting. Each anchor ID also serves as the pattern key for that illumination. The 90 B frames absent from this mapping are the probes.
- The file `/workspace/assets/settings.json` gives the 90 recorded probe settings sorted numerically, including repeats. Use each entry exactly once. A setting may occur under multiple SLM patterns. The B measurements use settings 4 through 47 inclusive.
- A single illumination pattern can decorrelate quickly with wavelength. Different illuminations can have related spatial responses near a common wavelength. The detector samples have not been interpolated or mixed.

## Output

Write `/workspace/answer.json` as one UTF-8 JSON object keyed by exactly the 90 probe IDs. Each value must be a two-element array containing the associated pattern key string followed by the integer probe setting. Use each pattern key for exactly three probes. No duplicate keys, extra fields or commentary.

Reward is 1 when all probe pattern identities and settings match the acquisition records exactly, and 0 otherwise.
