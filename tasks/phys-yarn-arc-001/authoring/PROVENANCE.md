# Limited-angle yarn tomography

The measured micro-CT volume and derived centerlines come from Axel Bral, Lode Daelemans and Joris Degroote (2022), [Ghent University dataset](https://doi.org/10.5281/zenodo.7244118), Dataset_TRJ.zip. Modified scan, projections and labels retain GPL-3.0-or-later. See COPYING.

## Modifications

The projection pipeline samples 213 real planes at source indices 32 to 3424 inclusive with stride 16. After Gaussian smoothing, background subtraction and nonnegative clipping, it simulates 121 parallel projections over a single 120-degree arc. Exponential transmission is quantized to grayscale and encoded as H.264. These are synthetic radiographs from measured material geometry. The simulation omits scatter, beam hardening and scanner noise beyond the source image. The original scanner projections are unavailable here.

The two ordered face lists are independently shuffled. The label audit uses the full 3393-plane centerlines to compute the winding classes and checks that sampling preserves them. Upstream traces derive from skeletonization and manual bridge separation on the same scan. This validates against a separate annotation of the same object. It cannot establish unique physical ground truth. The requested observables constrain connectivity and pairwise winding, which do not specify a complete braid.



Reconstruction uses the Fourier slice relation and iterative projection onto measured frequencies and a bounded density range. Each tracker simultaneously fits multiple soft-edged cross sections with a motion prior and accounts for fibers entering the field. Forward and reverse fits propose candidate connections. The last stage identifies trajectories with collisions or large accelerations and jointly selects disjoint continuations using curvature costs. Local recovery is approximate. Only the two requested topological observables are scored.
