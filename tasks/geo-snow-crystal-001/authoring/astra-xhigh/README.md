# Offline failure analysis

**GPT-6.3 Astra, xhigh · reward 0**

The model mixed four particle records in batch 7, including two frames from the same camera assigned to a single particle.

## What went wrong

Rows 235, 247, 248 and 249 form one connected set of grouping errors. Every image appears once. There is no independent middle-camera error among groups with the correct membership. The following IDs omit the common `B07F` prefix.

| Submitted row | Frames | Acquisition evidence |
|---|---|---|
| 235 | 42, 12, 36 | 12 and 42 are a pair from chunk 754, row 97. Frame 36 belongs with 57 in chunk 39, row 182. |
| 247 | 10, 75 | Both came from camera 0, at different triggers in chunk 3052. |
| 248 | 28, 57 | Frame 28 is the center view paired with 10 in chunk 3052, row 119. Frame 57 is the other view of 36. |
| 249 | 41, 84 | This is missing frame 75. The full trigger in chunk 3052, row 205 has center 84 and flanks 41 and 75. |

The source of confusion is visible in [10](../../environment/assets/B07F10.png), [28](../../environment/assets/B07F28.png) and [75](../../environment/assets/B07F75.png). They are 103, 103 and 104 pixels high. Both 10 and 28 show a bulky cluster on the left, a thin connecting arm and a separate lobe on the right. The projected width changes from 182 to 135 pixels. Frame 75 instead has a compact, nearly square outline with the lower extension under the main mass. Matching 10 with 75 loses the lateral branch correspondence.

The incorrect triple in row 235 also illustrates why testing a triple in isolation can be misleading. The center hypothesis 42 gives a normalized projection residual of 0.0428 versus 0.0955 and 0.1560 for 12 and 36, using the measurement in [PROVENANCE.md](../PROVENANCE.md). This plausible projection combines different particles. The independent camera records in [source.json](../source.json) resolve the identity error.

## Conditions and evidence

Codex CLI on Windows launched an isolated workspace containing only `instruction.md` and `assets/` as task inputs. Web search, plugins and workspace networking were disabled. Two outbound TCP checks under the offline sandbox account returned access denied (10013). Model inference was handled by the host. The workspace had no reference code, annotations from the hidden test folder or verifier. The agent and verifier both exited normally.

The selected failed attempt is recorded in [run.json](trial-1/run.json). The [trajectory](trial-1/trajectory.jsonl) contains completed tool events, commands and agent messages. Machine paths are normalized. Command output is represented by length and SHA-256. The [submitted file](trial-1/answer.json) and [report](trial-1/report.json) preserve their contents with LF line endings. The input manifests cover both the packaged and staged task inputs. Regrading the exported answer in a fresh offline verifier workspace reproduced the report.

## Replay from the task directory

```bash
python tests/evaluate.py --gt tests/gt.json --pred authoring/astra-xhigh/trial-1/answer.json --reward /tmp/vle-reward.txt --report /tmp/vle-report.json
diff -u authoring/astra-xhigh/trial-1/report.json /tmp/vle-report.json
cat /tmp/vle-reward.txt
```
