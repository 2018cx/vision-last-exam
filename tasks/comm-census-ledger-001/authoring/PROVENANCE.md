# Paris census register audit

The [POPP datasets](https://doi.org/10.5281/zenodo.6581158) by Constum et al. pair archival pages with line-level transcriptions. See the [recognition study](https://hal.science/hal-03675614) and NOTICE for attribution. The original entries date to 1926. The two separate indexes are constructed for this task.

## Sampling and transcription

Use all sixteen pages of the Generic test split, 30 body lines per page. The source page names are in [pages.json](pages.json). For page width w, retain columns floor(0.78w) through w - 1 at full height and native resolution. This omits the identifying columns while retaining the printed header, rules, occupation and administration fields.

In Generic/lines/labels.json the final two cells of each ten-field line correspond to the two rightmost columns. Include every row with a nonempty occupation and exactly five ASCII digits after removing spaces in the final cell. POPP uses the currency sign as the empty-cell marker. Read the two-digit line suffix as zero-based. The scored row is that index plus one.

For the occupation token, case-fold, use Unicode NFD and retain alphanumeric characters. This treats accents and spacing uniformly and preserves abbreviations. Give the reader the exact inventory of tokens and digit strings with their page frequencies. Both inventories are sorted independently. The scored pairs are copied from the original row association. The Oracle writes this fixed register.

## Why both columns matter

The 192 queried rows contain 108 occupation tokens and 45 distinct codes. Eight tokens occur with multiple codes, and 22 codes have multiple occupation tokens. For example, a single two-letter token on page D takes four different codes. Counting from the header and following both sides of the ruling distinguishes them.

Even with perfect occupation readings and the best fixed code for each page and token chosen using the labels, this lookup achieves at most 177 exact pairs. In the opposite direction the upper bound for this lookup is 133. Assigning both inventories alphabetically in row order gives 9 exact pairs. The best of 1,000 seeded independent shuffles gives 15. There are more than 10^247 assignments consistent with the frequencies alone. These controls test specific shortcuts.

## Competing readings

Use the source labels to identify every occupation that occurs on the same page with more than one code. This gives 28 rows across seven page and occupation combinations. The [vertical intervals](row_intervals.json) are zero-based and exclude the bottom endpoint. The source audit checks both columns and the line coordinates against POPP's ALTO files for all 28 rows.

Three of these combinations have exactly two distinct codes differing in a single digit. In each, exchanging the codes leaves both frequency tables, the occupations and even the multiset of complete occupation-code pairs intact. The distinction resides in which physical line carries each stroke.

Fix every row’s occupation and give the complete multiset of paired records on each page. For a token appearing n times with code multiplicities m, the possible placements number n! divided by the product of m! over its codes. Across the seven sets the factors are 2, 2, 10, 120, 3, 360 and 24. Their product is 124,416,000. This counts the arrangements left unresolved by the two specified inputs alone. The diagnostic also checks each unequal-code exchange against the paired records.

| Page and token | Rows | Evidence in column 15 |
|---|---|---|
| [A](../environment/assets/A.png) · gondhotel | 11, 15 | The curved terminal 3 in 18373 extends below the crossing stroke. Row 15 ends in the tall 1 of 18371. |
| [C](../environment/assets/C.png) · d | 03, 26 | Both occupation cells use ditto marks. The terminal 4 in 18374 and 7 in 18377 can be checked against the preceding rows on the same sheet. |
| [M](../environment/assets/M.png) · eingenieur | 06, 11, 27 | The second digit distinguishes 12174 from 13174. The horizontal strokes intersect the digits at different heights. See the [submitted reading](astra-xhigh/README.md). |

On [page P](../environment/assets/P.png) compare the four occurrences of neant at rows 11, 16, 19 and 23. The cancellation line crosses a different part of each number. Keep the printed row boundaries as the reference. The source checks do not require interpreting an occupation as a particular employer.

The archived answer resolves six of the seven competing sets, including two of the three single-digit contrasts. The [diagnostic](competition.py) reports exact rows and complete sets separately. It also constructs an image-free assignment. It estimates token-code affinity from co-occurrences on other pages, rewards matching multiplicities and uses maximum-weight bipartite assignment while preserving the input order of row numbers. This recovers 13 of 192 rows and no complete competing set.

## Reproduction

Download popp.zip from the linked Zenodo record (published MD5 1e6b0b56a6843421711b45ad2f5d0eaa). Run from the task directory with Python 3.11, Pillow, NumPy and SciPy. The first command compares every supplied pixel, reconstructs the row associations and checks both published indexes. The remaining checks use only packaged files.

```bash
python authoring/check_source.py /path/to/popp.zip
python authoring/controls.py
python authoring/competition.py
```
