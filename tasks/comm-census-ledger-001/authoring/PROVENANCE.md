# Paris census register audit

The [POPP datasets](https://doi.org/10.5281/zenodo.6581158) by Constum et al. pair archival pages with line-level transcriptions. See the [recognition study](https://hal.science/hal-03675614) and NOTICE for attribution. The original entries date to 1926. The two separate indexes are constructed for this task.

## Sampling and transcription

Use all sixteen pages of the Generic test split, 30 body lines per page. The source page names are in [pages.json](pages.json). For page width w, retain columns floor(0.78w) through w - 1 at full height and native resolution. This omits the identifying columns while retaining the printed header, rules, occupation and administration fields.

In Generic/lines/labels.json the final two cells of each ten-field line correspond to the two rightmost columns. Include every row with a nonempty occupation and exactly five ASCII digits after removing spaces in the final cell. POPP uses the currency sign as the empty-cell marker. Read the two-digit line suffix as zero-based. The scored row is that index plus one.

For the occupation token, case-fold, use Unicode NFD and retain alphanumeric characters. This treats accents and spacing uniformly and preserves abbreviations. Give the reader the exact inventory of tokens and digit strings with their page frequencies. Both inventories are sorted independently. The scored pairs are copied from the original row association. The Oracle writes this fixed register.

## Why both columns matter

The 192 queried rows contain 108 occupation tokens and 45 distinct codes. Eight tokens occur with multiple codes, and 22 codes have multiple occupation tokens. For example, a single two-letter token on page D takes four different codes. Counting from the header and following both sides of the ruling distinguishes them.

Even with perfect occupation readings and the best fixed code for each page and token chosen using the labels, this lookup achieves at most 177 exact pairs. In the opposite direction the upper bound for this lookup is 133. Assigning both inventories alphabetically in row order gives 9 exact pairs. The best of 1,000 seeded independent shuffles gives 15. There are more than 10^247 assignments consistent with the frequencies alone. These controls test specific shortcuts.

## Reproduction

Download popp.zip from the linked Zenodo record (published MD5 1e6b0b56a6843421711b45ad2f5d0eaa). Run from the task directory with Python 3.11 and Pillow. The first command compares every supplied pixel, reconstructs the row associations and checks both published indexes. The second uses only packaged files.

```bash
python authoring/check_source.py /path/to/popp.zip
python authoring/controls.py
```
