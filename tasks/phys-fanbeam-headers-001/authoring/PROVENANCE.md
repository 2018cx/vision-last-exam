# Registration of native walnut X-ray scans

Hämäläinen et al. released the [measurement archive](https://doi.org/10.5281/zenodo.1254206) under CC BY 4.0. The [acquisition notes](https://arxiv.org/abs/1502.04064) describe the geometry. The reference and the dense exposure sequence come from separate acquisitions.

## Source audit

Run `python authoring/check_source.py FullSizeSinograms.mat` with the task dependencies. The audit checks the MD5 of the archive member, regenerates all extraction coordinates, checks disjointness and compares every PNG sample against its original integer count.

Each half revolution has an eight-by-six stratified sample of detector and angular positions. Each stratum supplies one native 88-channel by 24-exposure rectangle. Both halves use fresh draws. A separate random generator assigns file IDs within each half. The script uses the entire sample. Storage transposes the arrays so that each PNG row corresponds to one exposure. The target is the zero-based index of the first sample on each axis. The answer key comes from those indices before registration.

## Image evidence

Run `python authoring/controls.py` from the task directory. This diagnostic ranks the 525 × 229 possible origins for each burst. Only the final rank calculation reads the labels.

- The detector pitch is 0.05 mm, giving a nominal source-to-detector distance of 6,000 channels. For a channel u and center c, the ray makes an angle of arctan((u − c) / 6000) with the central ray. An opposing measurement reverses the detector coordinate and shifts the view by half a turn plus a correction for twice this angle. The sparse scan places the central ray at channel 1142 by minimizing the spread of log-count differences along opposing rays.
- For each candidate, compute a gain-invariant residual in log intensity. Use the views with the smallest angular interpolation error and combine direct and opposing residuals. A summed-area table and correlations evaluate all starts.
- At angles common to both scans, estimate the subpixel displacement of the detector profiles. The allowed origins differ by three channels. Fit the constant, cosine and sine components of the displacement modulo this pitch to avoid interpreting a grid step as physical drift. Repeat registration with the fitted correction.

The largest rank of a source position falls from 28 to 11 after fitting. The rank diagnostic measures how much the public measurements constrain registration. Exact origin checks use the full native acquisition. The verifier never fits an image or thresholds a residual.
