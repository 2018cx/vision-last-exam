# Rejoin the Paris census occupation register

In a set of 1926 Paris census sheets, two indexes survive for each page. One records the handwritten occupation entries and the other records the five-digit entries in the adjacent administration column. Both preserve multiplicity but have lost their row associations. Reconstruct the joint register from the page images.

## Reading the pages

The files `A.png` through `P.png` in `/workspace/assets/` show the right edge of sixteen census pages at native resolution. Read the column headed PROFESSION (14) and the adjacent column (15) on the right. There are 30 body rows per page, numbered from 1 immediately below the header, including blank rows. Follow the printed row divisions across both columns. Entries can extend over a ruling. Some digits have a horizontal stroke drawn through them.

The file `register.json` lists each page's queried row numbers and two separate frequency tables. Use each token and code exactly as many times as listed on that page. Rows outside the query list do not consume entries. The two tables are independently sorted.

Occupation tokens are archival readings in lowercase with accents, spaces and punctuation removed. Retain abbreviations and prefixes. A ditto entry such as d with a raised circle is represented by the token d. Match the mark itself rather than expanding it to the occupation above. Copy the inventory token exactly. Read the five digits in the administration column on that row, ignoring spacing and horizontal strokes. The same occupation can appear with different codes.

## Output and scoring

Write `/workspace/answer.json` as a single UTF-8 JSON object. For each of the 192 queried rows use the uppercase page letter followed by the two-digit body row number as the key. The value must be a two-element JSON array of strings [occupation token, five-digit code]. Include every queried key exactly once, with no extra keys or commentary. Reward is 1 if every pair is correct and 0 otherwise.
