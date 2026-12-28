# Offline failure analysis

**GPT-6.3 Astra, xhigh · reward 0**

The model mistook two exposures from the same camera for different views of one snow particle. A false triple with plausible parallax displaced the companions of several partial observations.

## What went wrong

The error spans four particle records. The following links refer to the original detector crops. The trigger and camera identities can be checked directly in [source.json](../source.json).

- The submitted pair [wide silhouette](../../environment/assets/B07F10.png) and [compact silhouette](../../environment/assets/B07F75.png) came from the same camera at different times. At 103 and 104 pixels high, they look similar in scale. The wide silhouette has a bulky left cluster, a thin connecting arm and a separate lobe on the right. Its [true companion](../../environment/assets/B07F28.png) preserves this arrangement as the projected width changes from 182 to 135 pixels.
- The compact silhouette belongs with a [center exposure](../../environment/assets/B07F84.png) and [opposite flank](../../environment/assets/B07F41.png) that were submitted as a pair.
- The wide silhouette's true companion was instead matched with [a different particle](../../environment/assets/B07F57.png). That particle's [other view](../../environment/assets/B07F36.png) was used to complete an unrelated pair.
- The resulting false triple has a normalized projection residual of 0.0428 at the [proposed center](../../environment/assets/B07F42.png), versus 0.0955 and 0.1560 at the [other member of the pair](../../environment/assets/B07F12.png) and the unrelated view. This passes the same local geometric test used in curation. The [distractor control](../PROVENANCE.md) measures how often this ambiguity arises.

## Conditions and evidence

Codex CLI on Windows launched an isolated workspace containing only `instruction.md` and `assets/` as task inputs. Web search, plugins and workspace networking were disabled. Two outbound TCP checks under the offline sandbox account returned access denied (10013). Model inference was handled by the host. The workspace had no reference code, annotations from the hidden test folder or verifier. The agent and verifier both exited normally.

The selected failed attempt is recorded in [run.json](trial-1/run.json). The [trajectory](trial-1/trajectory.jsonl) contains completed tool events, commands and agent messages. Machine paths are normalized. Command output is represented by length and SHA-256. The [submitted file](trial-1/answer.json) and [report](trial-1/report.json) preserve their contents with LF line endings. The input manifests cover both the packaged and staged task inputs. Regrading the exported answer in a fresh offline verifier workspace reproduced the report.

## Replay from the task directory

```bash
python tests/evaluate.py --gt tests/gt.json --pred authoring/astra-xhigh/trial-1/answer.json --reward /tmp/vle-reward.txt --report /tmp/vle-report.json
diff -u authoring/astra-xhigh/trial-1/report.json /tmp/vle-report.json
cat /tmp/vle-reward.txt
```
