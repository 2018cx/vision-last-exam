# Repeated entries in the Paris census

The archival question is which physical line an index image belongs to. The card readings and page totals are supplied. None of the 1,920 physical rows is marked as a target. At preview scale a 196 by 64 entry spans about 8.17 by 2.67 pixels. Magnifying a thumbnail enlarges these integrated intensities. Distinguishing occurrences depends on how pen strokes, cancellation marks and ruling lines contribute to adjacent samples.

## Source and inclusion rule

[Constum et al., POPP](https://doi.org/10.5281/zenodo.6581158), 1926 Paris census, Archives de Paris. See [NOTICE](../NOTICE) for attribution, changes and CC BY 4.0. The two image products represent the same scans. Card and opening filenames use randomized labels. No pair of cards has a pixel-identical full-width suffix and prefix, even one scanline high. The source audit checks this directly.

Across all Generic splits, parse ten-field line records and remove spaces from the final field. Rank five-digit codes by the number of openings with that code on both facing pages. Take the two most widespread readings, 18377 and 22408. Use every opening with both readings on both pages and every occurrence of either reading on those pages. This gives 32 openings, 64 pages and 191 plus 181 entries. The selection function takes only the source labels as input.

The archive identifies the opening, side and zero-based body row in each line filename. Add one to that row for the answer row. The private [index](index.json) records two independently shuffled ID assignments. The oracle uses the resulting catalog links. The verifier compares the exact mapping. Neither depends on image-matching scores.

## Competing occurrences

A block consists of all listed slots on one page with one reading. There are 95 blocks with multiple occurrences (339 cards) and 33 singletons. Even given the correct page for every card, exchanging either member of any of 566 same-block pairs preserves every text and page constraint. The product of the block factorials exceeds 10^117. Even given the entire list of target rows and their readings, a uniform code-compatible guess has probability 1 / (191! × 181!).

On [P28R](../environment/assets/P28R.png), [C039](../environment/assets/C039.png) belongs to row 19. Its best individual cost falls on a different page, P27L. The complete assignment must respect both the reading counts and the row occupancies.

## Public-input controls

[align.py](align.py) reads only the supplied images and register. It estimates the vertical pitch and phase from the periodic rulings in the body of each page and locates the bottom border jointly on facing pages. That gives 30 candidate rows per page, including blanks.

The coarse fit integrates high-resolution ink over possible thumbnail sampling positions. It estimates the drift of the column from cards on the same page. A second fit accounts for the fact that Lanczos samples near the crop boundary also depend on ink outside the card. It uses the surrounding preview samples to estimate the contribution from inside the crop, weighting the residual by its conditional covariance under a white texture model. The final integer assignment uses one placement per card, at most one card per row and exact per-page reading totals.

| Control | Error counted | Repeated | Singleton |
| --- | --- | ---: | ---: |
| Independent lowest residual | Wrong page | 17 | 3 |
| Grid, quotas and row exclusivity | Wrong location | 1 | 0 |
| Joint fit with boundary context | Wrong location | 0 | 0 |

The controls use 12 initial and 16 refinement phases per axis. The independent control only predicts a page. The other controls recover both page and body row. The ground truth comes from the source catalog, independently of these fits. Only [audit.py](audit.py) reads the answer key to measure errors. A prompt-only enumeration and a sorted metadata-only allocation respecting all per-page reading totals both receive reward 0.

Run from the task directory with the environment dependencies. The last argument to the audit is optional.

```bash
OPENBLAS_NUM_THREADS=3 python authoring/align.py environment/assets /tmp/ledger-fit
python authoring/audit.py /tmp/ledger-fit authoring/astra-xhigh/failure/answer.json
```

## Source reproduction

Use Pillow 11.3.0 and NumPy in a separate authoring environment for pixel-identical resizing. The released PNGs are fixed inputs. The source audit reads the Generic labels, double-page PNGs and line TIFFs from `popp.zip` (archive MD5 `1e6b0b56a6843421711b45ad2f5d0eaa`). It regenerates the complete inventory, all card and slot links, and every pixel. The left and right strips span 39.5–53.5% and 83.5–98.5% of the scan width respectively, at full height before reduction. Cards are centered vertically at the right edge of each original line.

```bash
python authoring/check_source.py /path/to/popp.zip
```
