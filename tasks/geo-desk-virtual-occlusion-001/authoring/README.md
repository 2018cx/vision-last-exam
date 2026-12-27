# Five-view reconstruction and occlusion

Five RGB views, a marked copy of the reference and 20 physical anchors support 69 queries. There are 34 front and 35 occluded markers. Four continuous checks and one visibility check per query give 345 checks. All must pass. The projected pixel tolerance is five pixels.

## Construction

The five images span a narrower part of the trajectory. Leaving out view-1 and view-6 keeps at least three recorded observations per anchor. The 63-query development pool and 34 additional near-contact queries cover all seven original views. I kept every query targeting one of the five supplied views. The ID gaps preserve the source correspondence. The additional markers combine three anchors. Their original normalized absolute clearances were 0.035 to 0.065 on complete local depth patches spanning at most 0.030. They were screened for texture, multiview agreement and stable independent RGB reconstruction before blind evaluation.

A five-pixel limit requires accurate registration of the tracking camera to the photographs. I started from the recorded motion-capture poses, used reciprocal ORB matches outside a 12-pixel exclusion radius around the anchors in the reference, and checked both depth patches for local continuity and agreement. A trimmed rotation fit aligns the rays while keeping the camera center fixed. The estimator uses neither a submitted answer nor a reference prediction. All target measurements are regenerated from that pose and the raw registered depth. For every query the largest stable centered square up to 15 by 15 pixels supplies the median depth. The minimum accepted width is nine pixels. Absolute clearance must exceed the full observed depth span. The original seven-frame measurements used to fuse anchor depths remain in the authoring ledger. Only the five listed photographs and their reference markings are solver inputs.

To replay the measurement step in a scratch task copy, run \`python authoring/reproduction/register.py . /path/to/rgbd_dataset_freiburg1_desk.tgz\` with the task dependencies. This verifies the original archive digest and regenerates the key from the query definitions, recorded poses and physical anchor measurements. Each ray's range, depth spread, patch width and clearance are in \`tests/evidence.json\`.

## Independent positive control

Run \`python solution/visibility.py environment/assets /tmp/prediction.json\` followed by \`python tests/evaluate.py tests/gt.json /tmp/prediction.json /tmp/reward.txt /tmp/report.json\`. The solver uses only RGB and public JSON inputs. It fits a shared camera and lens model using SIFT correspondences, then repeats with forward/backward optical flow refinement and a stronger calibration prior. Each reconstruction sweeps depth against other views and checks the clearance sign. The continuous predictions are averaged only after the two classifications agree. The supplied reference is a cached output of this procedure. It passes all 345 checks with maximum pixel error 4.8811 or less.

## Historical evidence

The original validation directory and historical build script cover the calibrated 72-query release. The small table below refers to that release.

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

## Source

J. Sturm, N. Engelhard, F. Endres, W. Burgard and D. Cremers, *A Benchmark for the Evaluation of RGB-D SLAM Systems*, IROS 2012. [Official dataset](https://cvg.cit.tum.de/data/datasets/rgbd-dataset), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), fr1/desk [original archive](https://webshare.cvg.cit.tum.de/g/rgbd/dataset/freiburg1/rgbd_dataset_freiburg1_desk.tgz), SHA-256 e983d6830916e66dc4a46a71368046b149b283de87769690e7aa4e0b9483530c. Five original photographs and one annotated reference copy are distributed. No visible human faces. Screen text is blurred. No audio or PNG metadata.
