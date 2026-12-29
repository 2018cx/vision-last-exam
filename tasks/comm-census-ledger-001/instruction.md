# Restore the row links of a Paris census index

The same administrative codes recur in many hands and often recur within a single page. Reconnect each detached entry to its exact occurrence in the original register. The transcription is already known.

## Two views of the archive

Files are under /workspace/assets/. The grayscale PNGs come from two representations of the same 1926 census material.

- Each card C001.png through C372.png is a 196 by 64 pixel crop at the right end of a line image from the page transcription archive. Cards keep the original orientation of those line images.
- P01 through P32 identify double-page scans. The suffix L or R denotes the left or right page. Each page preview shows the right-hand columns at 1/24 of the original scan dimensions in each direction, rounded to whole pixels (Lanczos resampling). The preview retains the page skew. The two representations may differ slightly in rotation, sampling and crop origin.
- The administrative entries lie in the rightmost ruled column. Each card covers about 8 by 2.7 preview pixels. Each page has 30 body rows numbered 01 through 30 from the top below the printed header. Count blank rows. Writing may cross a ruling, and cancellation strokes can run through several digits.

The file register.json gives the archival reading of each card in `cards` and the number of occurrences of each target reading on each page in `counts`. Other writing remains visible as context. Card IDs are arbitrary. Both the locations of the target rows and their links to the detached images must be recovered.

## Deliverable

Write /workspace/answer.json as one UTF-8 JSON object mapping every card ID without its extension to the physical row where it originated. Use the page ID followed by a hyphen and the two-digit body row number, in the form PnnL-rr or PnnR-rr. Count from 01 to 30 on each side independently. Each physical row can be used at most once. Respect the per-page counts for each reading. Do not include duplicate keys, additional fields or prose.

Reward is 1 for the exact archival assignment and 0 otherwise.
