Source: CytoNuke Dataset, https://doi.org/10.5281/zenodo.15310323, publicly released CC BY 4.0 per official Zenodo API record https://zenodo.org/api/records/15310323 and landing page; license https://creativecommons.org/licenses/by/4.0/. Source archive SHA256 834836444fe749cc48daa7557458ba578bc00306a59286896e3d29666e98777a. The dataset contains actual H&E histology images with human annotations in COCO format. We use only nucleus geometry (category 0), not molecular markers, tumor classes, identification or diagnosis. No patient identifiers or clinical source filenames appear in the exposed assets.

Each 80×80 color crop is extracted from an actual 256×256 image centered on the expert annotated nucleus, preserving original pixels without rescaling. One candidate mask is the source annotation rasterized at half-pixel polygon coordinate precision. The three distractors are real annotations from other source images, centered in the same manner, with similar area (within 0.83–1.20 of target) and overlapping shape (IoU between 0.52–0.78), so all four masks are genuine contour shapes and share rasterization and centroid alignment. Candidate ordering is randomized. No distractor has near-identical geometry to the expert outline. Cases containing cropped/incomplete target contours are excluded. The task is selecting segmentation geometry, not replicating arbitrary exact boundary pixels.

100 audit cases from 35 source images. Before any model testing, cases were selected for agreement of two visible-only metrics: robust hematoxylin inner/outer contrast and directional alignment of image density gradient with the contour normal, both with a positive margin against all distractors. At least one distractor in each case outranks the source contour in a simpler mean-intensity or unoriented gradient metric, preventing simple one-statistic shortcuts. In the independent reference rerun on the exact solver-visible files, both rankings independently select the expert contour in all 100 cases; evaluation 100/100. Four malformed or incorrect controls reject. The frozen local solver-only inputs were tested in three independent GPT-6.2 Sol High blind runs (97/100, 100/100, 98/100; 1/3 exact pass). The local reference and grader were run; actual Harbor/Docker evaluation has not been run. Ground truth and source annotation IDs remain private; solver assets contain only crops and candidates.

## Image-disjoint control

The two supplied scores generalize poorly beyond the screen used to build the 100 cases. To test this, I excluded every source image that contributed a target or a distractor. Five of the 83 images remained (COCO IDs 15, 17, 27, 51 and 52). This split is by image. Slides may recur.

Of 57 centered, uncropped nuclei, 43 could be paired with three matched distractors from three other held-out images. I kept all 43. The sampler uses only annotation geometry, the original area and IoU bounds, and seed 15310323. It freezes the candidate IDs and order before reading the RGB data. Some annotations recur as distractors.

| Scoring rule | Held out, correct / 43 |
| --- | ---: |
| Mean grayscale gradient along the inward normal, with darkness positive | 28 |
| Robust stain contrast | 13 |
| Clipped stain gradient along the inward normal | 32 |
| Supplied combined decision | 26 |

The first row is my implementation of a contour-normal baseline. It scores 90/100 on the original cases, compared with the reviewer's reported 95/100. The other rows use the reference formulas. The sum gives the same decision as the reference when the two rankings agree and breaks disagreement using their combined score. Only 12 held-out targets top both rankings. For example, for annotation 718, contrast favors 875 while the stain gradient favors 1417. Neither recovers the annotated contour.

The original screen guarantees agreement on the released cases. Its perfect reference result cannot estimate performance on independently sampled nuclei. This control measures the size of that selection effect without changing the scored images or the original failure example.

Run `python authoring/heldout.py "/path/to/CytoNuke Dataset.zip"` with the task dependencies. The ordered assignment SHA-256 is `42cbc2e0e778135a894e670770c17c087ecacd09a4ec093b07224ada1ba94fe5`.
