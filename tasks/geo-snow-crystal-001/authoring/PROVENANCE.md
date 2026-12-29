# Synchronized snow imaging

## What separates grouping from camera identification

The six room views in `geo-multicam-layout-001` have a common floor plan. In `geo-petrography-xpl-001` microscope views have overview scans. Here each particle has its own unknown 3D structure. The solver has to decide whether two matching projections already exhaust a trigger or a third image belongs with them. No common template or camera identifier is available.

Run `python authoring/controls.py` with NumPy, SciPy and Pillow on the submitted images. The acquisition indices supply the evaluation labels. These diagnostics leave the verifier unchanged.

| Cue for choosing a companion within each batch | Same trigger out of 768 |
|---|---:|
| Closest numeric filename | 12 |
| Closest log height | 20 |
| Closest log height and log width | 43 |
| Closest square-root normalized intensity histogram | 252 |

Each query chooses one other image by Euclidean distance, breaking ties lexicographically. Either companion of a three-view observation counts. These are local retrieval checks before enforcing global consistency.

**Center stability with known membership.** Across 192 true triples the recorded center minimizes the projection residual in each of five conditions. We use all rows, each row parity separately in the original coordinate system, and intensity exponents 0.45 and 0.65 in place of 0.55. The smallest gap to an alternative under native sampling is 0.01766 of image height. For this triple the residuals are 0.01803 for [B02F81](../environment/assets/B02F81.png), 0.05096 for [B02F43](../environment/assets/B02F43.png) and 0.03568 for [B02F82](../environment/assets/B02F82.png). The gap stays above 0.0169 under all four perturbations. The native measurement is also a selection criterion, so the perturbations are the additional stability check.

**False matches with partial membership.** Fix the true center and one true flank. Compare the missing flank against all 93 frames from other triggers in the batch. In 114 of 384 leave-one-flank-out trials, an unrelated frame gives a strictly lower residual than the recorded flank. Geometry alone can reward an incorrect group even with two known views. The [incorrect triple](astra-xhigh/README.md) shows how one false triple displaces companions across several partial observations.

## Source and sampling

Jacopo Grazioli, Gionata Ghiggi and Alexis Berne, [MASCDB](https://doi.org/10.5281/zenodo.8083133), CC BY 4.0. See the [instrument and data description](https://doi.org/10.1038/s41597-022-01269-7). The source is the synchronized three-camera array of the Multi-Angle Snowflake Camera, with views at nominal angles of −36, 0 and +36 degrees. Camera indices 0, 1 and 2 are denoted L, C and R. Each source key in `source.json` is chunk-row-camera. The first array index is 256 × chunk + row. Three views sharing that index are the ground truth, independent of all matching algorithms.

We use native grayscale data from chunks 39, 754, 1702, 1779, 3052, 3526 and 3658 of `MASCdb.zarr/data`. Trim the zero padding separately for each exposure and keep simultaneous triples at least 95 pixels high in every view. For triples the ground-truth row begins with recorded camera 1, followed by the other IDs in lexicographic order. A two-view record contains the two available IDs in lexicographic order. Order within a pair and order of the flanks are free.

Run `python authoring/check_source.py MASCdb.zarr.zip` with numcodecs, NumPy and Pillow, or pass the directory containing the extracted Zarr chunks. The check compares the original pixels and rebuilds the records from the shared trigger index and original camera IDs.

## Observable parallax

A point with horizontal coordinate x and depth z projects approximately to x cos θ ± z sin θ in the side views, with θ = 36°. Adding those views cancels depth. Subtracting the mean lateral position of each image removes unknown crop translations. We measure horizontal centroids at 33 equally spaced vertical brightness quantiles from 0.02 to 0.98. Weight each pixel by min(intensity, 100) raised to 0.55. Locate each quantile by interpolating between cumulative row masses measured halfway through each row. For each location compute the weighted horizontal centroid using a Gaussian vertical window of standard deviation 2 + 0.021 times the crop height in pixels, then subtract the mean of the 33 centroids. The mean absolute discrepancy between the sum of the flanks and 2 cos θ (rounded to 1.618) times the center profile, divided by center height, is the projection residual. This is a soft measurement because branches can occlude one another.

To exclude ambiguous middle views, we selected records where the true center residual was below 0.045 and below 55% of each alternate residual. Sorting the 355 eligible records by mean height, with source keys in lexical order for ties, gives windows of 36 similarly sized particles. The eight batches use zero-based windows 6, 2, 4, 3, 7, 0, 1 and 5. For each window, permute the 36 indices with NumPy default_rng using seeds 2, 6, 6, 0, 1, 3, 6 and 0 in batch order. For the first twelve indices draw one camera per record via integers(3) and withhold that exposure. We selected omission patterns with distinguishable two-view records. Frame IDs are randomized across cameras in each batch. The result contains 192 triples and 96 pairs from distinct original camera triggers.

## Matching evidence

Differences in vertical branch spacing, gaps and projected widths distinguish particles with similar overall heights. For complete observations the known camera angles give an additional check on which image lies between the other two. The common horizontal position of corresponding branches shifts with depth. A triple must fit those shifts consistently across different heights. For incomplete records, appearance and one-use constraints on the entire batch resolve the pairing. The acquisition index specifies every target independently. Even if the inventory of complete observations were given, one frame from a triple would still have 2,485 possible choices for its two partners.

The Oracle emits the fixed trigger records. The verifier treats both orders of a pair and both flank orders in a triple as equivalent.

## What can be recovered from frame IDs alone?

A batch has 96 named frames. Its 24 triples each designate a center and two interchangeable flanks. Its 12 pairs are unordered. Dividing out equivalent orders leaves `96! / (2^36 × 24! × 12!)` distinct legal reconstructions for exactly the same inventory. Even with perfect grouping, each of the 24 triples has three possible centers.

Run `python authoring/check_inventory.py` without opening any images. The filename-order control assigns every ID once and respects all batch sizes and row lengths. It recovers 0 of 288 particle groups. The verifier accepts all 288 individual order reversals allowed by the camera symmetries and rejects all 384 changes of center within a true triple. It also rejects 1,152 mutations covering duplicate rows, repeated frames, extra fields and trailing spaces in IDs.
