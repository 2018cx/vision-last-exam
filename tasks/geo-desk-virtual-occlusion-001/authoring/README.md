# Virtual-marker occlusion task, restored V4 replacement

J. Sturm, N. Engelhard, F. Endres, W. Burgard and D. Cremers, *A Benchmark for the Evaluation of RGB-D SLAM Systems*, IROS 2012. [Official dataset](https://cvg.cit.tum.de/data/datasets/rgbd-dataset), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), fr1/desk [original archive](https://webshare.cvg.cit.tum.de/g/rgbd/dataset/freiburg1/rgbd_dataset_freiburg1_desk.tgz), SHA-256 e983d6830916e66dc4a46a71368046b149b283de87769690e7aa4e0b9483530c. Seven RGB images retain original pixels; eighth annotated copy with green markers. All seven images previously inspected: no visible human faces, screen text blurred. No audio or PNG metadata.

The task asks for real first-surface depth and 3D intersection of the ray through a virtual marker. Registered Kinect depth in stable local patches and nearest independently recorded 100 Hz motion capture define physical truth. Reference and target camera median depth samples are fused along each reference ray and normalized by point O's fused reference axial depth, ~1.16546 m. A 15×15 valid target patch with full depth span ≤0.07 normalized is required; minimum clearance ≥0.105 (~12.24 cm). Fixed tolerances: pixel 12px, nearest surface depth .065 (~7.58 cm), clearance and 3D hit .080 (~9.32 cm), exact visibility. These account for finite-resolution matching, depth uncertainty and synchronization. Query candidate selection screens physically valid examples and independent RGB-only agreement before blind trials, across seven cameras and front/occluded conditions. Even oracle sparse geometry with closest visible-anchor depth fails many dense surface queries.

The independent positive solver uses SIFT reciprocal matching, essential matrices, multiview common-scale alignment, sparse robust bundle adjustment and local calibrated multi-view photometric plane sweep. It never reads sensor depths, camera poses or the ground-truth answers. Build script reconstructs candidate dataset and stores separately the actual independent RGB predictions used during construction. Only solver-visible images, intrinsics and queries are copied to agent image. Reproduction code included; place downloaded and extracted original archive in parent of working directory. Build with NumPy 2.3.5, Pillow 13, SciPy 1.17, OpenCV headless 5.1.0.95; run build.py after making package/environment/assets, package/tests, package/solution. To independently solve from public inputs, run authoring/reproduction/visibility.py solver-only answer.json.

Local independent RGB-only reconstruction passed all 360 checks (reward 1), including all 72 visibility decisions. The verifier rejected 11 malformed or incorrect negative controls. See authoring/validation/ for the answer, per-check results and input hashes.

## Calibration and depth audit of the reviewed version

The 357/360 result comes from Sol High run 3 on the [original calibrated task](https://github.com/2018cx/vision-last-exam/tree/22d546219253f79e546cb489147454a0fa451c86/tasks/geo-desk-virtual-occlusion-001). Only Q12 in view 1 failed. Projection error was 2.484 px and the occlusion class was correct. The three misses were surface depth (0.097416), clearance (0.103671) and 3D hit (0.112706). One incorrect range estimate affects all three. The submitted depth was 0.897038 against the measured median 0.994454.

| Original run | Ray | Depth error | Full 15 by 15 patch range | Failed checks |
| --- | --- | ---: | ---: | --- |
| 1 | Q19 | 0.071139 | 0.046505 | depth, clearance |
| 1 | Q26 | 0.075519 | 0.062979 | depth, 3D hit |
| 1 | Q48 | 0.155446 | 0.053369 | depth, clearance, 3D hit |
| 2 | Q19 | 0.155132 | 0.046505 | depth, clearance, 3D hit |
| 2 | Q48 | 0.110559 | 0.053369 | depth, clearance, 3D hit |
| 2 | Q67 | 0.077388 | 0.015445 | depth, 3D hit |
| 3 | Q12 | 0.097416 | 0.050109 | depth, clearance, 3D hit |

For each original query, compare the absolute depth error in the archived report to `sensor_patch_spread` in the corresponding entry of the original `tests/evidence.json`. Even the full observed depth span is smaller than the error on each of these rays. Sampling a different depth inside the measured patch cannot account for the discrepancies. This comparison leaves systematic registration and timing uncertainty unmeasured. Q48 belongs only to the calibrated pool.

The verifier adds an absolute numerical allowance of 1e-9 to each inclusive continuous threshold. For example, a depth error of 0.0650000005 is accepted and 0.065000002 is rejected. The visibility label and sign checks are exact.
