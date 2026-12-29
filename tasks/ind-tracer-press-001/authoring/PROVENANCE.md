# Contact tomography audit

## Source and scope

[Polikarpov, Kakade and Müller, TIP3D-V2](https://doi.org/10.5281/zenodo.22771386) published the Keyence LJ-S160 point clouds under CC BY 4.0. Use every archive with surface code M and its stacked configuration. The serials are 9, 16, 17, 18, 19, 20, 26, 27, 28, 29 and 35. The original laser coordinates determine the material geometry. The spring replicas, optical readout and press are simulations for this task.

[build.py](build.py) fits a background plane to the outer annulus beyond 62 mm, refitting after removing residuals over 0.35 mm. It retains every scan line, groups samples in 0.8 mm horizontal bins, and uses bins with at least six returns above 0.85 mm. The retained height is the median above that cutoff in mm. The replica has nominal pitch of 0.8 mm along each scan and 0.4 mm between lines. Independent lateral offsets range uniformly over +/-0.24 mm along x and +/-0.12 mm along y. The lateral offsets and the optical record are simulated. All comparisons use the resulting fixed continuous positions.

Each center becomes an independent vertical spring with an unloaded tip at the sampled height. The simulator chooses a soft or stiff spring independently with equal probability and aligns an optical marker according to that type. Neither stiffness nor the fluorescence imagery is supplied by TIP3D. This models instrumented components with two optically coded stiffness classes. The force law is for the transparent replica and does not estimate the elasticity of the original stack.

All 22,787 tips are projected. Every 9 by 18 block with at least twelve centers receives a pad. Its guide fixes the tilt and can carry a moment. The slope direction is independent of the heights. All 306 pads are graded. No image or pad is selected using reconstruction residuals or model results.

## What a magnified panel contains

[crowding.py](crowding.py) replays all 528 specimen panels, matches the original pixels and measures the spacing to the nearest other active emitter for each loaded tip. Of 73,411 active projections of load-bearing tips, 47,421 have another active center less than a pixel away. In 68,118 the separation is below one full width at half maximum of the optical spot (2.24 pixels). Of the 2,257 loaded tips, 1,792 have at most two active views with that much separation. Enlarging a frame preserves these mixed intensities. The geometry and polarization evidence must be combined across the orbit. The width criterion measures crowding and does not establish a psychophysical threshold.

## Optical evidence

The reference constellation is fixed and contains seven equally bright beads. A consistent affine fit to the lower panel ties each projected ray in the upper panel to the specimen. The upper panel has a 0.95 pixel Gaussian width, intermittent activation and Poisson counting noise. The analyzer cycles through six settings while the camera changes pose. Each coating has its own fixed multiplier drawn uniformly from 0.5 to 1.5. At 30 degrees a stiff marker can have peak 23.125 to 69.375 and a soft one 13.375 to 40.125. These intervals overlap even before shot noise. At the two extrema of modulation, 0 and 90 degrees, 1,633 loaded tips have no isolated active observation at either angle under the same width criterion. Only 264 have an isolated observation at both. A tip can be dark or buried under another signal. Estimating its type requires comparing amplitudes at the same 3D point across poses and accounting for overlapping emissions.

The 0.4 mm transverse pitch spans at most 2 pixels at 5 pixels/mm before lateral offsets or height differences. A single optical spot has 2.24 pixel width at half maximum. To probe the effect of superposition, [resolution.py](resolution.py) uses a conditional measurement model. It replays the instrument and checks every input pixel. It takes the site coordinates and blink states as known to form the optical basis. Each site's brightness has two fitted coefficients, a mean and a cosine term. Joint sparse least squares recovers them from the upper panels. The sign of the fitted cosine term predicts stiffness. Camera maps come from the bead panels. The audit subtracts contributions of other sites and refits tip positions from nominal lateral centers and half-millimeter height bins.

This measures how localization and class errors propagate into force balance given the correct associations. Blind reconstruction must also find the sites and separate blinking emitters in the mixtures.

| Quantity | Median error | 95th percentile | Maximum | Limit |
|---|---:|---:|---:|---:|
| Center, mm | 0.01257 | 0.06135 | 0.20073 | 0.24 |
| Height, mm | 0.00319 | 0.01143 | 0.03106 | 0.12 |
| Stiff share | 0.00224 | 0.01012 | 0.02675 | 0.08 |

Errors are rounded upward. The fit uses 40 to 47 calibrated frames per tray. Stiffness disagreements total 0 across the 22,787 sites. The table includes the propagated effects across all 306 pads.

The pressure center tolerance is 30% of the horizontal pitch. The height tolerance corresponds to 0.6 projected pixel and the share tolerance to 0.4 N of the 5 N load.

## Physical cross-check

Pressure is determined by the force balance, independent of illumination. Let h be the height of each tip after subtracting the known pad tilt. The sum of k max(0, h - H) is continuous and strictly decreasing below the largest h. The specified positive load therefore gives a unique H. The verifier sorts the tips by h and solves on the active interval. [mechanics.py](mechanics.py) independently brackets the balance by bisection, checks total force, compares all four outputs within 1e-9 and probes inclusive and just-outside tolerances.

The pads load 2,257 springs. There are 296 pads with several loaded tips, 267 with both stiffnesses carrying force and 131 on which the highest adjusted tip differs from the most loaded one. Initial touch alone misses the subsequent redistribution.

| Control | Pads rejected |
|---|---:|
| Exact leading tip alone with its actual spring type | 290 |
| Measured geometry with all tips soft | 295 |
| Measured geometry with all tips stiff | 245 |
| True types and heights with lateral positions snapped to nominal centers | 16 |
| Metadata only, pad centers with fixed height and share | 306 |

A blank submission also scores zero. Even one uniformly guessed pressure center inside a 7.2 mm square has probability at most pi times 0.24 squared divided by 7.2 squared, below 0.35%, before testing height or load share.

## Reproduction

From the task directory, place the unmodified M-*.zip archives in SRC. The source rebuild used pandas 2.3.2, NumPy 1.26.4 and Pillow 11.3.0. Compare pixels after PNG decoding. The measurement audit also needs SciPy 1.14 or later for the sparse least-squares fit.

```bash
python authoring/build.py "$SRC" /tmp/replica /tmp/replica.json
python -c 'import json; assert json.load(open("/tmp/replica.json")) == json.load(open("tests/gt.json"))'
python authoring/resolution.py environment/assets tests/gt.json "$SRC"
python authoring/mechanics.py
python authoring/crowding.py "$SRC"
```
