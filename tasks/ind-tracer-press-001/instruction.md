# Map the load on a segmented press

A transparent replica of each of eleven scanned industrial stacks carries an array of vertical, independently compressible spring tips. Each tip is tagged with a blinking polarized emitter that identifies its spring type. You are given only unloaded images. Predict how a set of fixed-tilt pads will sit under load and where the resultant vertical force will act.

## Inspection records

Under /workspace/assets/, each Tnn has 48 grayscale PNGs of the same set of points from different views, in arbitrary order. Each 600 by 640 image contains two 600 by 320 exposures in exactly the same pose. The upper panel shows the specimen and the lower panel shows a calibration fixture in its place. Pixel centers in each panel start at (0, 0) at top left, with u increasing right and v down.

This is a simulated telecentric fluorescence instrument. A point (x, y, z) in millimeters projects to (u, v) by a per-view affine map with two orthogonal rows of length 5 pixels/mm in its linear part. The views go around the specimen with varying elevation, roll and translation. The replica is transparent. Every active point contributes a circular Gaussian centered at its projected location, sampled at pixel centers. Intensities add before readout. Contributions more than five pixel indices from the nearest pixel in either axis are truncated. There is no background. Each occupied site has one emitter at its unloaded spring tip. It is active independently with probability 0.68 per view. Its Gaussian sigma is 0.95 pixel. Each emitter has its own fixed brightness multiplier g in [0.5, 1.5], independent of stiffness. The instrument cycles a linear analyzer through six angles. For file number n (01 to 48), the setting in degrees is 30 times the remainder of (n - 1) divided by 6. For an active tip at setting A, the peak is

    g (36.5 + 19.5 c cos(2 A)),

where c = +1 for a stiff spring and -1 for a soft spring. The same tip has the same g and c across all views. Its peak before photon noise depends on the analyzer setting, independently of the camera pose. Each upper panel records independent Poisson photon counts with the summed intensity as mean, clipped at 255. Both spring types occur. There is no quota on their numbers. An inactive tip still carries a spring.

The lower panel is a long exposure of seven steady reference beads with equal peak 175 and sigma 1.45 pixels. It records summed intensity rounded to the nearest integer and clipped at 255 without photon noise. Beads may overlap in projection. Their (x, y, z) coordinates in mm are

    (-26, -16, 2), (27, -15, 4), (-15, 23, 6), (17, 20, 18),
    (-25, 2, 25), (14, -24, 23), (8, 4, 11).

## Contact geometry

The replica has nominal sites at (0.8 i, 0.4 j + 0.2) mm for integer i between -69 and 69 and integer j between -139 and 138. Each site is empty or holds one point. The actual point position is displaced from the nominal site by up to 0.24 mm in x and 0.12 mm in y. The point remains fixed throughout acquisition. Its height is between 0.85 and 28 mm and need not be on a lattice. Only point centers can make contact.

For each tray, pads.json lists the pads to measure in order. A row [a, b, sx, sy] defines a square covering sites with |i - 9a| <= 4 and -9 <= j - 18b <= 8. Each listed pad covers at least twelve occupied sites. There can be points outside all listed pads. The lower face of the descending pad has equation

    z = H + sx (x - 7.2 a) + sy (y - 7.2 b).

## Load calculation

Each pad is held at its specified tilt by a guide and loaded independently with **5 N**. Springs act vertically with no lateral shift or coupling. Soft springs have stiffness k = 1 N/mm, stiff springs k = 4 N/mm. For every occupied site under the pad, use its actual position and unloaded tip height z. Treat the springs as ideal with unrestricted compression travel. The upward force in newtons is

    f = k max(0, z - H - sx (x - 7.2 a) - sy (y - 7.2 b)).

Find the unique H at which the sum of f equals 5. The center of pressure is the pair of force-weighted mean coordinates X and Y in the tray frame. The stiff load share S is the sum of forces on stiff springs divided by 5.

## Deliverable

Write /workspace/answer.json as one UTF-8 JSON object keyed by the tray IDs in pads.json. For each tray give an array in the supplied pad order. Each element must be [X, Y, H, S] with four finite numbers. The first three are in millimeters and S is a fraction in [0, 1]. No duplicate keys, extra fields or prose.

Every pad must have Euclidean center error at most 0.24 mm, absolute H error at most 0.12 mm and absolute S error at most 0.08. All limits are inclusive. Reward is 1 if every pad passes and 0 otherwise.
