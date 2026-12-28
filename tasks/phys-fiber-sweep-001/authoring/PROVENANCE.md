# Multimode fiber spectroscopy

## Can the log alone fix the answers?

Run `python authoring/no_image.py`. This control draws 100 candidate reconstructions using only filenames, anchors and the laser log. Each uses every log entry once, assigns three probes to each illumination and avoids repeated settings within a pattern. The best draw recovers one exact pair out of 90. The average is 0.10 pairs. This is a seeded combinatorial baseline, separate from any model evaluation. Permuting probe filenames preserves all these constraints.

## Independent check on withheld physical measurements

Run `python authoring/continuity.py dataset.zip`. At each recorded probe setting, average the two neighboring exposures 10 pm to either side in the original archive. Neither exposure is in the task. Compare their mean image with the released probe using pixelwise Pearson correlation. Repeat at the same wavelength for each other probe-bank pattern whose two neighbors are also withheld. The recorded pattern beats the strongest alternative for 76 of 90 probes. Median correlations are 0.3422 for the recorded pattern and 0.2367 for the strongest competitor. With the pattern fixed, the recorded midpoint beats both eligible shifts of 20 pm, or the only eligible shift, for 87 of 90 probes. The source filenames determine the labels. These out-of-task measurements check physical continuity and do not enter scoring.

## Separating illumination from wavelength

The measurement problem differs from indexing reciprocal lattices in `phys-multilattice-field-audit-001`. Here the observed intensity arises from interference in the fiber. The two banks have disjoint illumination patterns. A probe must be associated with a known illumination even when a different illumination looks more similar.

The calibration bank demonstrates the confound directly. Across 1,050 pairs of reference frames with different illuminations at the same setting, mean pixelwise Pearson correlation is 0.15585. For a fixed illumination separated by 20 pm it is 0.11155 across 336 pairs. At 40 pm it falls to 0.05979 across 322 pairs. These are measurements of the provided exposures.

Run `python authoring/controls.py` with NumPy, SciPy and Pillow. Match probes to anchors by Pearson correlation with three slots per anchor. Separately match the probes to the 90 recorded laser slots using their mean correlation with the seven references at each setting. Each assignment maximizes the sum of scores. The last column counts probes with both fields correct. The checker reads the acquisition labels only after computing these controls.

| Pixel input | Illumination / 90 | Setting / 90 | Both / 90 |
|---|---:|---:|---:|
| Native | 5 | 40 | 1 |
| Subtract reference mean image | 7 | 40 | 3 |
| Same subtraction, even rows only | 7 | 40 | 3 |
| Same subtraction, odd rows only | 6 | 40 | 2 |
| Same subtraction, independently shuffle each probe's pixels | 6 | 2 | 0 |

Replacing the mean with the strongest of the seven correlations gives 42 correct settings after background subtraction. The shuffled control retains each residual intensity histogram and the entire log. It destroys detector-coordinate correspondence. The slot constraints alone do little to localize wavelengths. A useful comparison must also account for the way the response changes across adjacent settings and for agreement among the three probes sharing one anchor.

## Source and sampling

S. Kurekci, S. S. Kahraman and E. Yuce, [Speckle Images for Single-Pixel Multimode Fiber Spectrometer](https://doi.org/10.5281/zenodo.7195860), CC BY 4.0. The published archive `dataset.zip` has MD5 `efac6abba72225ed3e0eef172f38bf49`. Each original test filename records the laser setting and fixed spatial light modulator (SLM) pattern. Those acquisition indices give the positions directly. The source index and full attribution are in `source.json` and `../NOTICE`.

The reference library uses SLM indices 3, 7, 8, 11, 23, 24, 25, 37, 38, 39, 40, 43, 44, 45 in that order. To simulate a reduced calibration scan, retain the odd WAV indices of odd-numbered reference patterns and the even WAV indices of even-numbered patterns, numbering by position in this list starting at one. All 50 settings have seven library measurements. The second bank uses 30 further SLM patterns. For each pattern, one randomly selected frame is an anchor and the other three are probes. The sorted multiset of settings simulates a preserved laser log with missing links to frame IDs. All frames are original samples in the 120 by 120 core window from columns 98 through 217 and rows 68 through 187, zero based. Random IDs remove the acquisition names in bank B. Run `python authoring/check_source.py dataset.zip` to verify all 470 crops, the reference library, the anchor for each pattern, the laser log and the 90 exact answers.

## Reading the measurement

The illumination pattern changes how the fiber modes are excited. For a fixed pattern, the response against the seven available patterns at a given wavelength and the complementary seven at adjacent wavelengths carries information about both illumination and laser setting. The anchor specifies one position on that response. All three probes must be consistent with the same illumination at their individual grid settings. The assignment must also exhaust the recorded counts at every wavelength.

For each pattern we selected two exposures separated by at least 16 steps and two more separated by at least six steps from one another and at least four from the first two. During curation, the first two served as a calibration pair with the full reference library to screen for discernible spectral responses. The staggered reference scan retains half of that library. One of the four measurements was then selected uniformly as the sole labeled exposure. The task provides no division of the probes into calibration and test subsets. The acquisition indices give a single recorded assignment. The Oracle writes that fixed answer and the verifier compares each identity and grid index exactly.
