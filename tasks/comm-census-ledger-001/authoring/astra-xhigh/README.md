# Offline failure analysis

**GPT-6.3 Astra, xhigh · reward 0**

Astra assigned the two codes to the wrong occurrences of the same occupation on page M. Its answer satisfies both frequency tables on every page.

## What went wrong

The discrepancy is one transposition. On [page M](../../environment/assets/M.png), rows 06, 11 and 27 have the same occupation token. The cancellation strokes pass through the distinguishing digit in column 15. The published line transcriptions and the page ALTO file place the entries as follows.

| Row | Native vertical interval, zero-based pixels | POPP code | Submitted code |
|---|---|---|---|
| M06 | 450 to 513 | 12174 | 13174 |
| M11 | 719 to 782 | 12174 | 12174 |
| M27 | 1576 to 1639 | 13174 | 12174 |

The agent enlarged the three entries together. In event `item_83` it interpreted the rounded lower stroke in M06 as part of a 3. The crossing line runs through the lower part of that digit, while in M11 the line crosses the top. Compare the second digit with the same writer's M11 and M27 in the rightmost column. The input inventory gives two copies of 12174 and one of 13174. Assigning 13174 to M06 leaves 12174 for M27. The counts therefore agree even though the physical row links differ.

The verifier reports 190 exact rows out of 192. Exchanging just the two code strings restores the archival associations. Both source representations belong to the same published annotation set.

## Conditions and evidence

Codex CLI on Windows launched an isolated workspace containing only `instruction.md` and `assets/` as task inputs. Web search, plugins and workspace networking were disabled. Two outbound TCP checks under the offline sandbox account returned access denied (10013). Model inference was handled by the host. The workspace had no reference code, annotations from the hidden test folder or verifier. The agent and verifier both exited normally.

The failed submission is documented in [run.json](failure/run.json). The [trajectory](failure/trajectory.jsonl) contains completed tool events, commands and agent messages. Machine paths are normalized. Command output is represented by length and SHA-256. The [submitted file](failure/answer.json) and [report](failure/report.json) preserve their contents with LF line endings. The input manifests cover both the packaged and staged task inputs. Regrading the exported answer in a fresh offline verifier workspace reproduced the report.

## Replay from the task directory

```bash
python tests/evaluate.py --gt tests/gt.json --pred authoring/astra-xhigh/failure/answer.json --reward /tmp/vle-reward.txt --report /tmp/vle-report.json
diff -u authoring/astra-xhigh/failure/report.json /tmp/vle-report.json
cat /tmp/vle-reward.txt
```
