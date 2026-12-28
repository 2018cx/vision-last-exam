# Offline failure analysis

**GPT-6.3 Astra, xhigh · reward 0**

The model cyclically permuted three laser settings. Direct image correlation favors the incorrect cycle on both interleaved halves of the detector, while withheld measurements support the acquisition labels.

## What went wrong

The submitted answer uses each recorded laser slot and every anchor exactly as often as required. The verifier localizes the error to wavelength assignment. The three affected probes have the recorded illumination identities, so exchanging anchors cannot explain the mismatch.

## A false spectral match under a fixed laser log

| Probe | Anchor | Recorded setting | Submitted setting | Recorded correlation | Submitted correlation |
|---|---|---:|---:|---:|---:|
| [B064](../../environment/assets/B064.png) | B038 | 47 | 46 | 0.06274 | 0.11463 |
| [B069](../../environment/assets/B069.png) | B052 | 46 | 45 | 0.09887 | 0.08886 |
| [B100](../../environment/assets/B100.png) | B026 | 45 | 47 | -0.03359 | 0.01528 |

The three offsets are -10, -10 and +20 pm. This cycle preserves the complete laser histogram. For each probe and candidate setting, flatten the native detector intensities and average the Pearson correlations with the seven reference frames at that setting. Two of the three local responses favor the wrong setting. Moving one step also changes which seven reference illuminations are observed. Moving two steps retains the same reference illuminations but changes the interference pattern.

Summing these correlations gives 0.128 for the recorded cycle versus 0.219 for the submitted one. Restricting the calculation to zero-based even columns gives 0.128 versus 0.219. Odd columns give 0.128 versus 0.219. This spatial diagnostic explains why maximizing visual similarity is unreliable. The trajectory documents additional features and joint optimization.

## Cross-check on independent exposures

For B100, take the same illumination B026 from [the original archive](../PROVENANCE.md) and average its exposures at settings 44 and 46. The correlation with this midpoint estimate for setting 45 is 0.3290. Averaging settings 46 and 48 instead, to estimate setting 47, gives 0.2118. These comparison exposures were withheld from the workspace. They support the acquisition record independently of the reference-bank similarity. See [the source map](../source.json) and [continuity check](../continuity.py).

## Conditions and evidence

Codex CLI on Windows launched an isolated workspace containing only `instruction.md` and `assets/` as task inputs. Web search, plugins and workspace networking were disabled. Two outbound TCP checks under the offline sandbox account returned access denied (10013). Model inference was handled by the host. The workspace had no reference code, annotations from the hidden test folder or verifier. The agent and verifier both exited normally.

The selected failed attempt is recorded in [run.json](trial-1/run.json). The [trajectory](trial-1/trajectory.jsonl) contains completed tool events, commands and agent messages. Machine paths are normalized. Command output is represented by length and SHA-256. The [submitted file](trial-1/answer.json) and [report](trial-1/report.json) preserve their contents with LF line endings. The input manifests cover both the packaged and staged task inputs. Regrading the exported answer in a fresh offline verifier workspace reproduced the report.

## Replay from the task directory

```bash
python tests/evaluate.py --gt tests/gt.json --pred authoring/astra-xhigh/trial-1/answer.json --reward /tmp/vle-reward.txt --report /tmp/vle-report.json
diff -u authoring/astra-xhigh/trial-1/report.json /tmp/vle-report.json
cat /tmp/vle-reward.txt
```
