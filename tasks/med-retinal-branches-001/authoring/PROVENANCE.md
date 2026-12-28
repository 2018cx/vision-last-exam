# Tracing retinal branches through crossings

## Source and sampling

Photographs come from [Fundus-AVSeg](https://doi.org/10.1038/s41597-025-05381-2) by Deng et al. The original test images and expert-reviewed labels used here are from [Fundus-AVSeg-7C](https://doi.org/10.5281/zenodo.23277451) by Sathit Intajag and Patama Bhurayanontachai, CC BY 4.0. See `../NOTICE`. The archive `Fundus-AVSeg-7C-Test.tar.xz` has MD5 `a27c1423f9da6500af69732f1ebd2f96`. No augmented photographs enter the task. Each photo was exported at native resolution with an anonymous identifier. The source map remains outside the solver workspace.

## Expert ground truth

Use the centroid of the optic disc (32), rounded to the nearest pixel, to center a disk of radius 110 pixels. Its exclusion removes the common origin of the major vessels. Use separate masks for veins (12) and arteries (24), adding the crossing regions (20) to both. Never join different vessel types. Every query is on an unambiguous single-type pixel and has exactly one seed in its component. The letter suffix is the vessel type of both endpoints.

Run `python authoring/check_source.py Fundus-AVSeg-7C-Test.tar.xz` with NumPy, SciPy and Pillow. This compares the decoded RGB arrays, verifies the labeled examples and checks every seed association against four versions of the masks. The first two use eight- and four-neighbor connectivity. The third uses four-neighbor connectivity after a 3 by 3 minimum filter. The fourth additionally excludes low-contrast pixels from this eroded mask. Compute the difference of green-channel Gaussian averages at scales 7 and 1.15 pixels, divide by the larger of 28 and the local background at scale 7, take the maximum in a 5 by 5 neighborhood and require a value above 0.022. These checks guard against brittle pixel connections. The score uses the fixed expert labels.

## Sampling and solvability

Select interior points on visible branches with one proximal seed per eligible tree. Choose separated distal queries, prioritizing long routes that cross other vessels. Query centers have at least 52 pixels of mutual separation in their field. The 288 assignments involve 126 distinct seeds. In 253 cases, excluding crossing pixels disconnects the endpoints even with eight-neighbor connectivity. The median straight-line distance to the seed is 464 pixels. The nearest seed in the image is incorrect in 220 cases.

Follow both vessel margins back toward the disc, checking direction and caliber on either side of each overlap. A narrow branch can join a wider parent. A central reflex does not split the vessel. Trace the connection before comparing the tree's color, width and central reflex to the artery and vein examples in that field. Use multiple sections along the tree for this comparison. The reference examples are separate from the seed and query sets. The fixed Oracle emits the annotation-derived answer.
