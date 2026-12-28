# Recover the middle view of falling snow particles

Three cameras at the same elevation capture each falling particle simultaneously. The center camera looks straight across the sampling volume. The flanking cameras view the same volume at nominal horizontal angles of −36° and +36° from this axis. A three-view shape analysis requires the center view of each particle.

You have eight batches of 96 grayscale PNGs in `/workspace/assets/`. Each batch contains 36 different particles. Only batch membership is preserved. Recover the simultaneous observations and identify the center exposure in each complete observation.

- Twenty-four particles per batch have three views, one from each camera.
- Twelve have two views from distinct cameras. A single exposure was withheld from each of these records to model incomplete capture. Any camera may be missing, including the center.

- The filename stem is the frame ID, with a batch prefix B01 through B08 followed by F and a random two-digit index. All camera and particle identities were removed. Work within each batch.
- All views are upright with the top row at the top. The images retain their native pixel scale and handedness. Outer zero padding has been trimmed independently, so the crop origins can differ.
- Each batch groups particles of similar height. The particles were selected for discernible horizontal parallax across their branching structures. Focus, brightness and visibility of individual branches can vary between views.

Write `/workspace/answer.json` as one UTF-8 JSON array of 288 rows. Each row must be an array of frame ID strings without extensions. Use two IDs in either order for a pair. Use three IDs for a triple, with the center exposure first and the two flanking exposures in either order. Include every frame exactly once. No headers or additional fields.

The binary reward is 1 if every particle grouping is correct and every triple starts with its center exposure, and 0 otherwise. Row order, order within pairs and flank order within triples are free.
