# Offline failure analysis

**GPT-6.3 Astra, xhigh · reward 0**

B05 trades a lateral shift for an earlier angle. B14 shifts the detector origin at the correct angle. In both windows the displaced footprint retains most of the same attenuation structure.

## What went wrong

The agent matched profiles with a fan-beam model and estimated gain and alignment corrections. The source coordinates let us separate a coupled angle and detector error from a detector-only error.

**B05.** The submitted [1875, 1104] starts three channels to the right and two exposures early relative to [1872, 1106]. This is a lateral offset of 0.15 mm combined with a rotation offset of −0.6°. A sloping feature in a sinogram changes apparent detector position as the specimen turns. Shifting both axes can therefore preserve its apparent alignment. The two footprints share 1,870 recorded samples. In the public diagnostic the same-direction residual favors the displaced location while the opposing-ray residual favors the source location.

**B14.** The submitted [1650, 936] moves three channels left of [1653, 936] with no change in acquisition time. The two footprints cover 85 common channels across the same 24 exposures. Local gain correction preserves much of their similar profile shape. The resulting match places the left edge on the neighboring detector interval.

**Source replay.** Run `python authoring/compare_headers.py FullSizeSinograms.mat` with the archive member identified in the [source audit](../PROVENANCE.md). The script verifies the source digest, checks exact count equality at each recorded origin and extracts the submitted rectangle from the same acquisition. Comparing corresponding pixels gives root mean square differences of 13.21 counts for B05 and 12.66 for B14. This comparison uses the original dense scan only after the answer is frozen.

## Conditions and evidence

Codex CLI on Windows launched an isolated workspace containing only `instruction.md` and `assets/` as task inputs. Web search, plugins and workspace networking were disabled. Two outbound TCP checks under the offline sandbox account returned access denied (10013). Model inference was handled by the host. The workspace had no reference code, annotations from the hidden test folder or verifier. The agent and verifier both exited normally.

The failed submission is documented in [run.json](failure/run.json). The [trajectory](failure/trajectory.jsonl) contains completed tool events, commands and agent messages. Machine paths are normalized. Command output is represented by length and SHA-256. The [submitted file](failure/answer.json) and [report](failure/report.json) preserve their contents with LF line endings. The input manifests cover both the packaged and staged task inputs. Regrading the exported answer in a fresh offline verifier workspace reproduced the report.

## Replay from the task directory

```bash
python tests/evaluate.py --gt tests/gt.json --pred authoring/astra-xhigh/failure/answer.json --reward /tmp/vle-reward.txt --report /tmp/vle-report.json
diff -u authoring/astra-xhigh/failure/report.json /tmp/vle-report.json
cat /tmp/vle-reward.txt
```
