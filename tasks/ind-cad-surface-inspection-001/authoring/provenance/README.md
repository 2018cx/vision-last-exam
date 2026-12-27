# Recovering the calibration and transferring surface points

All four crops share one lens setting. Calibration is given in crop coordinates. Each nominal center is the corresponding original principal point minus its crop origin and one common offset. The nominal centers were constructed by rounding each crop-adjusted coordinate to the nearest integer and subtracting (4, 5). The ratio of focal lengths is rounded to six decimal places. For the second pair, compute the distance between the two annotated camera centers in the stationary object frame and round it to the nearest millimeter. Camera orientations and translation directions are withheld.

For each original silhouette keep rows and columns with zero-based indices divisible by four. Set all other samples to 127. Apply the same rule to each image channel. For P01, P02, P04 and P05 in that order, permute the interior four-sample packets as defined in the instruction. Use NumPy default_rng(878271) with one permutation per axis, rows before columns, shared between RGB and mask. The reference recovers the row and column paths independently by minimizing the total absolute RGB difference across seams under one-to-one assignment with fixed endpoints. The other axis is permuted the same way on the two sides of a seam, so it leaves this sum unchanged. The recovered paths visit each packet exactly once.

## Solvability

The reference samples viewpoints separately for each crop. It projects the public mesh, estimates the translation from the silhouette bounds and penalizes missed foreground more strongly than excess coverage because the object can be partially occluded. Nearest-neighbor interpolation initializes the coarse search. The triangle-coverage step scores only observed pixels. The final fit uses only the fully sampled scanlines. The asymmetry of the housing rim and the holes in the second part distinguish the candidate orientations.

The reference uses the measured separation of the second camera pair to set the common focal length. For each proposed pose update it transforms the two optical centers into the part frame and solves the resulting scalar distance equation over the public focal range. A robust contour fit adjusts the poses and regularizes the optical center toward the nominal value. A half-pixel interval accounts for quantization of silhouette crossings. The final pose refinement compares projected mesh boundaries, including holes, to the foreground transitions on sampled rows and columns. It penalizes boundary crossings outside the observed pixel intervals. Finally, exact intersections with the original mesh establish depth, the object-local surface point and its target projection. A second intersection in the target view determines self-occlusion.

To reproduce from the task directory, create an empty output directory and set `VLE_WORKSPACE_DIR` to its absolute path. Set `VLE_ASSETS_DIR` to the absolute path of `environment/assets` and run `sh solution/solve.sh` followed by `VLE_LOG_DIR=/tmp/verification sh tests/test.sh`. The solution does not read the annotations or verifier. The position and depth comparisons refer to the CAD surface under the annotated cameras. The sensor checks below establish the physical surface and visibility class. The verifier rejects a 1.01-pixel horizontal displacement at Q04 or a flipped visibility on that ray.

## Diagnosis of the original Sol High misses

On the [reviewed version](https://github.com/2018cx/vision-last-exam/tree/60f783f42af4a153e6c3ae47bcc6f5f5649d67ae/tasks/ind-cad-surface-inspection-001), both misses are Q04 from P01 to P02 at (31, 56). All four poses satisfy the pose test in both runs. All 48 visibility decisions are correct in each run. Recasting with the submitted poses gives the submitted depths to within 0.000001 mm.

| Sol High run | P01 MSSD (mm) | First hit Z (mm) | Local point error (mm) | Transfer error (px) |
| --- | ---: | ---: | ---: | ---: |
| 2 | 2.506 | 638.554 | 59.193 | 79.796 |
| 3 | 3.641 | 638.799 | 61.563 | 79.456 |

The annotated pose gives a first hit at 698.979 mm. Independent sensor depth is 702.7 mm. The ray is 12.81 pixels from the nearest background sample in the source mask. The discontinuity is inside the silhouette. At the annotated pose, perturbing the ray by two pixels along each axis gives depths from 696.914 to 700.882 mm. With the run 2 pose, moving two pixels right changes the hit from 638.554 to 699.633 mm. For run 3, a single pixel right changes 638.799 to 699.653 mm. A small pose shift brings a nearer surface across the ray. The triangle intersection is consistent with that shifted pose, and the resulting hit still projects to a visible point in P02.

To reproduce, load the poses from each archived `answer.json` in `authoring/validation/sol-high-r*/`. Call `solution/raycast.py`'s `query` on the P01 mesh with the source and target intrinsics in the `camera_K` section of `tests/gt.json`, first at (31, 56) and then with the offsets above. Repeat with `tests/gt.json` poses for the annotated result.

## Source and ray selection

Source T-LESS, Hodan et al., WACV 2017, https://bop.felk.cvut.cz/datasets/ ; pinned BOP distribution https://huggingface.co/datasets/bop-benchmark/tless/tree/5fd309a ; CC BY 4.0 https://creativecommons.org/licenses/by/4.0/. The same four verified real source crops and evaluation meshes as the RGB two-view construction are used. The hidden absolute poses continue to define the original target points, self-occlusion and physical measurements. No source depth images or pose annotations are part of solver assets.

Run `python authoring/provenance/choose_rays.py /path/to/tless /tmp/ray-check` from the task folder to regenerate the ray list, CAD measurements and sensor checks. The first argument must contain the original `test_primesense` tree listed in `source.json`. The script uses the original full masks and depth maps before scanline sampling.

Ray ground truth uses the independently annotated pose, crop-adjusted calibration and exact first positive CAD triangle intersection. Source sensor depth agreement <=6mm and target first-hit sensor depth agreement <=8mm are required for selection, with source mask margin >=6px and target mask margin >=4px. Select 12 spatially dispersed query pixels in each of four directions, with visible and occluded quotas subject to geometry availability. The candidate projection must be a definite visible hit (gap <=0.5mm) or hidden hit (gap >=15mm). Uniform ±2px perturbation must preserve class, with depth changes <=3mm and occluded gap >=12mm. No blind model responses influence ray selection. The stricter stability test replaces the prototype 6mm perturbation criterion before blind tests.

The archived Q04 failures refer to the original version with full rig extrinsics. Both versions use the same 48 source rays, source photographs and CAD geometry.
