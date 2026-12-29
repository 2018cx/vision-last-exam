# Offline failure analysis

**GPT-6.3 Astra, xhigh · reward 0**

GPT-6.3 Astra xhigh shifted both repeated readings on P19L down two rows. The error covers eight occurrences of 18377 and two of 22408. The page counts and unique-row constraint admit the entire shift.

## What went wrong

The bottom rule sets the absolute row numbering. In [P19L](../../environment/assets/P19L.png) a dark interior line competes with the border. The trajectory estimates the pitch from periodic contrast and numbers the rows backward from the darkest candidate near the bottom (items 26 and 28). Changing the right-edge estimate from 14 to 19.3 in item 43 also changed the columns used to locate the border.

| Profile columns, zero-based | Mean gray at y = 106 | Mean gray at y = 112 | Selected y | Pitch in pixels |
| --- | ---: | ---: | ---: | ---: |
| 4 through 17 | 118.21 | 119.86 | 106 | 3.022 |
| 0 through 12 | 136.46 | 128.54 | 112 | 3.023 |

The six-pixel displacement spans two ruling intervals. For example, C108 moved from row 01 to 03, C014 from 18 to 20 and C148 from 24 to 26. Local ink correspondences can survive this translation because the same image locations acquire different row labels. The [public fit](../align.py) uses the paired page borders and a common row pitch within each page to recover the physical numbering.

**Competing occurrences.** The verifier identifies 10 wrong locations in repeated page/reading blocks and zero in singleton blocks. All ten share the P19L offset. The [diagnostic](diagnose.py) reproduces both profiles from the public PNG, holds the submitted image locations fixed, and relabels them using the alternative border. This exactly accounts for the verifier's error set. Run `python authoring/astra-xhigh/diagnose.py` from the task directory.

## Conditions and evidence

Codex CLI on Windows launched an isolated workspace containing only `instruction.md` and `assets/` as task inputs. Web search, plugins and workspace networking were disabled. Two outbound TCP checks under the offline sandbox account returned access denied (10013). Model inference was handled by the host. The workspace had no reference code, annotations from the hidden test folder or verifier. The agent and verifier both exited normally.

The failed submission is documented in [run.json](failure/run.json). The [trajectory](failure/trajectory.jsonl) contains completed tool events, commands and agent messages. Machine paths are normalized. Command output is represented by length and SHA-256. The [submitted file](failure/answer.json) and [report](failure/report.json) preserve their contents with LF line endings. The input manifests cover both the packaged and staged task inputs. Regrading the exported answer in a fresh offline verifier workspace reproduced the report.

## Replay from the task directory

```bash
python tests/evaluate.py --gt tests/gt.json --pred authoring/astra-xhigh/failure/answer.json --reward /tmp/vle-reward.txt --report /tmp/vle-report.json
diff -u authoring/astra-xhigh/failure/report.json /tmp/vle-report.json
cat /tmp/vle-reward.txt
```
