# Cross-edition audit

## Two independent print records

The [1916](https://huggingface.co/datasets/grascii/gregg-preanniversary-words/tree/86510189d95b663de70b526598a0f74bb3537810) and [1930](https://huggingface.co/datasets/grascii/gregg-anniversary-words/tree/bcae29ad16fb00d9daa7f894ff01c0b566ac4db7) Gregg Shorthand Dictionary word corpora were digitized by Grascii. Both cards specify MIT. The underlying print sources and adaptation are identified in NOTICE.

[build.py](build.py) joins each unique normalized outline across editions and checks the case-folded English headword. There are 7,467 records common to both editions under these conditions. For each such record, replace one nonterminal token at a time with a wildcard. Include the union of all families containing at least two words, with the first and last tokens fixed. This gives 2,876 unique headwords and 1,426 overlapping families with 2,600 single-position contrasts. The rule is based solely on the archive, before any image matching. Identical code strings and identical case-folded headwords cannot occur twice in the selected set.

The new filing scheme assigns 1916 cards to 20 opening-stroke sheets and 1930 cards to 21 ending-stroke sheets. On each side, groups with fewer than 24 entries share a miscellaneous sheet. All 5,752 images retain their full extent and native scale. The original longhand, readings and file paths are absent from the public inputs.

## Where to look

Take the family K-?-SH on E17 and L17. These cards begin and end alike, including their destination files. The junction between them distinguishes a loop, a straight extension, a descending stem and other forms. Nine alternatives occur in the same pair of sheets. For example, E17-045 (caution, K-O-SH) and E17-318 (cushion, K-U-SH) correspond to L17 cells 42 and 88. [families.py](families.py) prints both source row indices and the readings of all nine. Pass any E or L cell IDs after the source directory to look up the same information for other links.

The proposed links must allow a common alphabetical order. Each link joins two chains. A directed cycle can pass through several files and invalidate a locally plausible choice even if counts agree. The paired view from [compare.py](compare.py) exposes the original ink for each assignment. This is an exact archival join. The number of cards and the interlocking constraints motivate a capacity challenge. There is no measured human accuracy or timing claim.

## Which constraints still require visual evidence?

[order.py](order.py) uses each sheet as a chain and joins the chains at proposed links. It finds a common order, then partitions that order into consecutive pairs. Whenever one side of a pair uses two distinct sheets, exchanging those two adjacent elements on that side preserves the order within every sheet. There are 1,320 such disjoint exchanges. Any subset of them can be applied. Thus at least 2^1320 assignments satisfy all sheet orders in this construction alone. Simultaneously exchanging them gives 2,640 wrong links and the verifier rejects it.

Another bound follows by concatenating the early files and interleaving the late files in every way consistent with their lengths. This gives 2876! divided by the product of the 21 late sheet length factorials, over 10^3465 distinct legal bijections. The ordered and shuffled file allocations both score zero.

## Image controls on all 2,876 links

[controls.py](controls.py) compares distance maps of the ink at native aspect ratio and after fitting the same box. The weight sets the contribution of log size after centering by edition. The middle column solves a minimum cost one-to-one assignment across all images. The last method selects the lowest cost pair of currently available sheet heads and consumes both. This enforces a common order, but an early error can propagate.

| Size weight | Independent nearest, errors | One-to-one, errors | Greedy common order, errors |
|---|---:|---:|---:|
| 0 | 1,732 | 1,601 | 2,841 |
| 0.2 | 1,641 | 1,491 | 2,852 |
| 0.6 | 1,897 | 1,804 | 2,842 |

The two-choice test in order.py gives the distance metric the correct partition of the 1,320 pairs in advance. Even with that information, it chooses the wrong pairing in 9, 9 and 13 cases respectively. A solver has to find which pairs of outlines to compare among 8,271,376 possible links.

## Reproduce

Save the two pinned data/train-00000-of-00001.parquet files as gregg.parquet and anny.parquet under SRC. Their SHA-256 digests are `a002500f26cfe6cc754917c8671c1d30bc2f32e3869160fd1c296d9137cf636d` and `6d4c46a4b6f24b547699431458861e663e68843a31e99bd9c9be56e3062c9e4e`. Use Python 3.11 or later, pandas with PyArrow, Pillow, NumPy and SciPy. Run from the task directory.

```bash
python authoring/build.py "$SRC" /tmp/cards /tmp/links.json
python -c 'import json; assert json.load(open("/tmp/links.json")) == json.load(open("tests/gt.json"))'
python authoring/families.py "$SRC"
python authoring/order.py
python authoring/controls.py environment/assets /tmp/visual
python authoring/compare.py /tmp/full.html
python authoring/compare.py /tmp/contested.html /tmp/visual-unique-0.2.json
```

The full view shows every pair. The contested view places the proposed alternative beside the two originals. All positions in these views start at one.
