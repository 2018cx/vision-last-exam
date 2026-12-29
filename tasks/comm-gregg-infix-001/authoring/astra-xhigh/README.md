# Offline failure analysis

**GPT-6.3 Astra, xhigh · reward 0**

The submitted bijection has 2,874/2,876 correct links. The two wrong links are a single exchange between L02 cell 28 and L09 cell 12. Both assignments admit a common alphabetical order across all 41 sheets.

## What went wrong

The two outlines share a broad upper arch and a lower returning curve. Follow the pen from the tip of the arch. In **cogent**, a short turn continues into the lower sweep. In **complainant**, the upper stroke ends before the lower sweep starts. The submission pairs the continuous form with the interrupted one in both directions.

| 1930 cell | Submitted 1916 cell | Archival 1916 cell | Headword | Normalized strokes | Source rows, 1916 and 1930, zero-based |
|---|---|---|---|---|---|
| L02-028 | E17-129 | E17-088 | cogent | K-O-PNT | 2657, 2232 |
| L09-012 | E17-088 | E17-129 | complainant | K-P-^-NT | 2877, 2417 |

The [junction check](junction.py) measures 8-connected components containing at least ten ink pixels. At grayscale cutoffs 96, 128 and 160, L02-028 and E17-088 each have one component. L09-012 and E17-129 each have two. At cutoff 128 the two areas are 224 and 155 pixels in 1930, and 288 and 224 pixels in 1916. This local test distinguishes the disputed links after their locations are known.

Run these commands from the task directory to check the order and inspect the ink. The source lookup uses the pinned tables described in [the source audit](../PROVENANCE.md).

```bash
python authoring/astra-xhigh/junction.py
python authoring/compare.py /tmp/exchange.html authoring/astra-xhigh/failure/answer.json
python authoring/families.py "$SRC" E17-088 E17-129
```

## Conditions and evidence

Codex CLI on Windows launched an isolated workspace containing only `instruction.md` and `assets/` as task inputs. Web search, plugins and workspace networking were disabled. Two outbound TCP checks under the offline sandbox account returned access denied (10013). Model inference was handled by the host. The workspace had no reference code, annotations from the hidden test folder or verifier. The agent and verifier both exited normally.

The failed submission is documented in [run.json](failure/run.json). The [trajectory](failure/trajectory.jsonl) contains completed tool events and agent messages. Command details are included where emitted by the CLI. Machine paths and host transport URLs are normalized. For command events that include output, the export records its length and SHA-256. The [submitted file](failure/answer.json) and [report](failure/report.json) preserve their contents with LF line endings. The input manifests cover both the packaged and staged task inputs. Regrading the exported answer in a fresh offline verifier workspace reproduced the report.

## Replay from the task directory

```bash
python tests/evaluate.py --gt tests/gt.json --pred authoring/astra-xhigh/failure/answer.json --reward /tmp/vle-reward.txt --report /tmp/vle-report.json
diff -u authoring/astra-xhigh/failure/report.json /tmp/vle-report.json
cat /tmp/vle-reward.txt
```
