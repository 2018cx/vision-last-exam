# Limited-angle yarn tomography

The measured micro-CT volume and derived centerlines come from Axel Bral, Lode Daelemans and Joris Degroote (2022), [Ghent University dataset](https://doi.org/10.5281/zenodo.7244118), Dataset_TRJ.zip. Modified scan, projections and labels retain GPL-3.0-or-later. See COPYING.

## Modifications

The projection pipeline samples 213 real planes at source indices 32 to 3424 inclusive with stride 16. After Gaussian smoothing, background subtraction and nonnegative clipping, it simulates 121 parallel projections over a single 120-degree arc. Exponential transmission is quantized to grayscale and encoded as H.264. These are synthetic radiographs from measured material geometry. The simulation omits scatter, beam hardening and scanner noise beyond the source image. The original scanner projections are unavailable here.

The two ordered face lists are independently shuffled. The label audit uses the full 3393-plane centerlines to compute the winding classes and checks that sampling preserves them. Upstream traces derive from skeletonization and manual bridge separation on the same scan. This validates against a separate annotation of the same object. It cannot establish unique physical ground truth. The requested observables constrain connectivity and pairwise winding, which do not specify a complete braid.



Reconstruction uses the Fourier slice relation and iterative projection onto measured frequencies and a bounded density range. Each tracker simultaneously fits multiple soft-edged cross sections with a motion prior and accounts for fibers entering the field. Forward and reverse fits propose candidate connections. The last stage identifies trajectories with collisions or large accelerations and jointly selects disjoint continuations using curvature costs. Local recovery is approximate. Only the two requested topological observables are scored.

## Reproduce the task

Download Dataset_TRJ.zip from the DOI above (archive MD5 158dc814e544476dca0fbb20ba03593f). Extract Geometry/original_slices/slice*.tif and Geometry/raw_center_lines/fiber*.txt, preserving both directories. From the task root, use Python 3.10 and a fresh output directory outside the repository.

```bash
python -m pip install numpy==1.26.4 numba==0.61.2 imageio-ffmpeg==0.8.2
# Match the tested OpenCV wheel while preserving the reference NumPy version.
python -m pip install --no-deps opencv-python-headless==5.1.0.95
python authoring/generate.py /path/to/Geometry /tmp/yarn-rebuild
```

The script uses every 16th uint16 TIFF from slice00032.tif through slice03424.tif. It applies a 9 by 9 Gaussian with sigma 1.35 pixels, subtracts 12500, clips negatives and divides by 40000. At each integer angle from −60° to +60°, the detector axis points along (cos θ, sin θ) in image coordinates. Center (459, 365.5) maps to column 600. Linear splatting onto adjacent bins gives projections.npy in angle, depth, detector order. Transmission is rounded from 250 exp(−projection / 100). The final row repeats row 212 for even height. FFmpeg encodes 121 gray frames at 10 fps with libx264, CRF 0, three threads, yuv420p and faststart.

Centerlines are sorted lexicographically by filename and retained if they span the two faces. Average duplicate positions at each depth and convert row/column to x/y. Two successive NumPy default_rng(10967) permutations independently order the two faces. The generator writes markers.txt for the final section of instruction.md and gt.json for tests/. It unwraps pair angles over all 3393 planes and checks the sampled result to 1e-8 degrees.

The reference build used FFmpeg 9.0.2 on Windows. Its input.mp4 SHA-256 is d8e788651b3c42c6901cce7f29094d74e8fa489889019966196b343c6878b0c5. Encoder builds may differ in container bytes. Compare decoded pixels when using a different build. The author replay used losslessly cached TIFF pixel arrays and upstream centerline files and reproduced identical projections, MP4 bytes, face lists and numeric labels.
