Source: David Geoffrey Waterman, *Semisynthetic 6-Lattice Diffraction Data Re-binned*, DOI https://doi.org/10.5281/zenodo.5569344, licensed CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Derived from Richard Gildea and Graeme Winter, *Semisynthetic Multi-Lattice Diffraction Data*, Diamond Light Source, DOI https://doi.org/10.5281/zenodo.10820, CC BY 4.0.

The underlying physical measurements were six separate diffraction sweeps of bovine pancreatic trypsin crystals at Diamond Light Source beamline I04. The original authors summed real acquired detector photon counts across six orientations and rebinned groups of four 0.1° exposures into 0.4° frames. "Semisynthetic" refers to combining the real physical measurements, not simulating Bragg spots. The 96 PNG images are exact unmodified 72×72 nonnegative detector pixel crops of source CBF composite exposures. No interpolation, annotations, synthetic distractors or clipping is applied. Calibration JSON extracts actual source instrument geometry from refined.expt. The source indexed reflection table refined.refl is private, and every reference observation is separately matched to exactly one source lattice and Miller index row with spatial centroid within 3 pixels and a source bounding box covering the observed exposure.

The local reference reconstructs from solver-visible PNGs and calibration only: finds physically significant resolved peaks under the specified photometry condition, estimates local background-corrected centroids, calculates the reciprocal scattering vector, searches the complete scan interval using all six scan-dependent orientation matrices, and chooses nearest Miller indices. All 332 observed peak tuples independently matched source indexed rows. The 24 fields have 70 repeated observations of the same Miller reflection in multiple exposures, two simultaneous peak pairs with overlapping source shoebox footprints, and minimum concurrent centroid separation 3.20679 pixels. The minimum runner-up residual margin is 0.02856035 and maximum best residual is 0.07899516. Midpoint-only indexing misassigns three observations. Independent centroid controls using the peak coordinate alone, a 3×3 weighted centroid, and a 7×7 weighted centroid each returned all 332 source-supported tuples.

No target pixel positions, number of qualifying peaks by field, or source-reflection table are present in solver inputs. The 0.2.0 archive detaches the region origins and removes absolute scan timing from filenames and metadata. The pixels and source-supported key are identical to v0.1.0. The reference searches all 24 candidate origins and 22 possible start exposures per stack, minimizing the RMS distance to integer Miller coordinates over the measured peaks. Eleven angles per exposure recover the correct registration for all 24 fields, with a minimum gap above 0.009 in RMS reciprocal-index units to the next registration. The recovered origins use each detector region exactly once. The reference then refines each peak over 101 angles per exposure before reporting absolute indices. The PNG metadata is empty. Source checksums are retained in authoring/source-sha256.txt; solver asset hashes in authoring/asset-sha256.txt.

Reproduction (local task entry-point verification, not an actual Harbor/Docker Oracle run):

    tmp=$(mktemp -d)
    cp -a environment/assets/. "$tmp/"
    VLE_WORKSPACE_DIR="$tmp" bash solution/solve.sh
    VLE_WORKSPACE_DIR="$tmp" VLE_LOG_DIR="$tmp/logs" bash tests/test.sh

The result is 332/332 correct observations, 0 false positives, 24/24 exact fields, binary reward 1.

## Historical calibration on 0.1.0

Five subsequent independent offline GPT-6.3 Astra xhigh trials each recovered all 332 observations and all 24 fields with the original attached acquisition headers. This motivated the detached-header registration problem in 0.2.0. The Sol results and packaging checks below refer to 0.1.0.

Three independent GPT-6.2 Sol High blind trials were completed on the frozen solver-visible instruction and assets, with no reference solution or source labels supplied. Final scores (correct observations / 332, false-positive observations, exact fields / 24, binary reward):

| Run | Correct | False positives | Exact fields | Reward |
| --- | ---: | ---: | ---: | ---: |
| 1 | 331 | 1 | 23 | 0 |
| 2 | 332 | 0 | 24 | 1 |
| 3 | 331 | 1 | 23 | 0 |

Observed pass rate 1/3 (33.3%). These are independent local blind runs, not official Harbor evaluation results. Seven rejection controls (missing output, blank, one missing observation, one extra observation, duplicate, noninteger index and entirely empty fields) produced reward 0; order-permutation of every correct observation set produced reward 1.

The packaging change is lossless: every unpacked asset is byte-for-byte identical to its original frozen solver-visible file and no answer is present. The unpacked package is tested again with the same solution/solve.sh and tests/test.sh.

## Source replay

Fetch the 25 CBF archives sum_01.cbf.bz2 through sum_25.cbf.bz2, refined.expt and refined.refl from the source DOI's record, https://zenodo.org/records/5569344, placing them in a local source directory. Validate against authoring/source-sha256.txt. The source decoder scripts are provided; in that source directory, compile source_decode.c to the executable decode and invoke source_decode_frames.py (Python, NumPy). For construction replay use NumPy 2.3.5, SciPy 1.17.0, Pillow, and MessagePack. Use the existing environment/assets/ directory containing the frozen calibration and then run VLE_DIFFRACTION_SOURCE=/absolute/path/to/source python authoring/build.py; confirm image checks against authoring/asset-sha256.txt. This procedure is not required by the solver.

## Independent close-alternative control

I reimplemented the three-sample diagnostic using annular backgrounds, positive intensity centroids, nearest integer indexing and one-to-one minimum-cost origin assignment. Both three-angle grids recover all 332 published observations. The fine grid uses the same assignment step to isolate the effect of angular sampling.

The control draws 72 by 72 windows from the first eight source exposures, with no detector overlap with the task or other control fields. A qualifying peak needs one and only one indexed DIALS centroid within three pixels whose bounding box spans the exposure. The source row supplies the label before indexing. Each field needs at least eight peaks, three lattices and one gap below 0.025 between the two best distinct index hypotheses on a 101-angle grid. I retained the first 24 qualifying fields in seed order (5569344), without testing whether any grid predicts the source label.

| Fractions of each exposure sampled | Registered stacks | Matched observations | Exact fields |
| --- | ---: | ---: | ---: |
| 0, 1/2, 1 | 24/24 | 342/362 | 10/24 |
| 1/6, 1/2, 5/6 | 24/24 | 339/362 | 10/24 |
| 101 evenly spaced, endpoints included | 24/24 | 340/362 | 9/24 |

Every registration was correct. The endpoint grid disagreed with the source on 20 peaks, including 11 with gaps below 0.025. At origin (513, 693), exposure 1, it assigned lattice 5 with indices (2, 34, 7) to row 5376 instead of lattice 0 with (-5, 11, 37). The fine grid recovered that row. At (1215, 856), exposure 2, all grids assigned lattice 3 with (-13, 6, -5) to row 5563 instead of lattice 2 with (-11, 7, -9). A closer integer fit to a measured centroid can therefore disagree with the integrated source assignment even at high angular resolution.

These windows test sensitivity to competing assignments. The unique nearby row supplies a comparison target, but does not establish that a blended spot has only one physical contributor. I kept the control separate from the graded fields for that reason.

For reproduction, decode sum_01 through sum_08 as above and place refined.refl beside the arrays. Run `python authoring/close_fields.py /path/to/source` with the task dependencies and msgpack. The script prints the detector origin, exposure, zero-based row, source and predicted indices, and residual gap for each disagreement.
