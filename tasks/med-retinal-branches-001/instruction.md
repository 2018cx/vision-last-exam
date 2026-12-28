# Trace retinal vessels through crossings

For each query in 16 color fundus photographs, identify the marked seed on the same vessel tree and classify that tree as arterial or venous. The photographs show the native appearance of the vessels. In particular, a central light reflex can look like a split, and unrelated vessels can lie alongside each other or cross.

## Landmarks

The file `/workspace/assets/points.json` maps each 1024 by 1024 PNG filename under `/workspace/assets/` to the following landmarks. Coordinates are zero-based pixel centers [x, y] from the top left, increasing rightward and downward.

- `center` is the center of an exclusion circle of radius 110 pixels around the optic disc. Exclude all pixels whose Euclidean distance from this center is at most 110.
- `examples` gives two known reference points inside the circle, one on an artery (A) and one on a vein (V). Use them to compare vessel appearance within this photograph. They are not seeds.
- `seeds` gives the positions of candidate seed IDs outside the circle. Their vessel types are unknown.
- `queries` gives the positions of 18 query IDs per photograph, for a total of 288. Both sets of IDs are randomized within each photograph.

## Tracing rule

Stay outside the exclusion circle. Follow the same tree through forks, in either direction. At an artery-vein crossing, continue along your vessel through the overlap without switching vessels. Both vessels occupy the crossing region. Never jump a gap or join neighboring vessels just because they run close together. A seed can serve several queries or none.

The reference for each query is the connected component of its vessel type in an expert-reviewed annotation. Crossing pixels are included in both type masks. Exactly one seed on the same tree lies in that component. All selected connections agree under four- and eight-neighbor connectivity and survive a one-pixel erosion of the vessel mask outside the circle.

## Output

Write `/workspace/answer.json` as one UTF-8 JSON object mapping each query ID to a string consisting of the seed ID, a hyphen, and the uppercase vessel type A or V. Use only seeds from the query's photograph. Include each query exactly once with no extra fields or commentary. The reward is 1 if all 288 seed IDs and vessel types match the expert annotation exactly, and 0 otherwise.
