# Offline failure analysis

**GPT-6.3 Astra, xhigh · reward 0**

The submission has 304/306 pads correct. One pad fails the stiff load fraction and one fails the pressure center. Independent bisection reproduced the same two decisions. Both contacts responsible for these errors were optically crowded in every active view.

## What went wrong

### T03, pad 30. A soft contact acquired the wrong polarization label

At site (14, 12) the fitted stiffness is 4 N/mm and the source stiffness is 1 N/mm. In all 32 active views another emitter lies within one full width at half maximum of the optical spot. In 22 views its center lies less than one pixel away. The fitted spring supports 1.211 N instead of 0.398 N. The reported stiff fraction is 0.708676 against 0.587671, an error of 0.121005 with a limit of 0.08. Keeping every fitted position and changing only this stiffness reduces the fraction error to 0.001592.

### T11, pad 36. A displaced height removes a load-bearing contact

At site (6, -10) the fit places the tip at 4.0634 mm instead of 6.2070 mm. In 27 of its 31 active views a neighboring center lies within one pixel. In all 31 it lies within one spot width at half maximum. The spring drops out of contact and the balance loses 0.742 N on the low-x side. The submitted center (7.36647, -5.41696) misses (7.07499, -5.30729) by 0.31142 mm, above the 0.24 mm limit.

The model averaged sampled predictions for this pad. Its fixed reconstruction has center error 0.33106 mm. Restoring just this height in that reconstruction reduces the error to 0.03282 mm. This comparison holds the other estimated parameters fixed.

### Reproduce the separation between imaging and mechanics

[contacts.json](contacts.json) contains the model's fitted contact records for the two disputed pads, cropped from the saved T03 and T11 reconstructions. Rows contain X, Y, Z and stiffness. For T11 the file also contains the 240 four-value predictions averaged by the model after dropping the first quarter of 320 samples. [repairpress.py](repairpress.py) checks the T03 estimate and T11 sample mean against the submitted values within 1e-8, then varies the disputed parameters independently. [loadreport.py](loadreport.py) regrades all pads by bisection. [illumination.py](illumination.py) replays and checks the original pixels and reports active views and neighbor counts for every loaded tip.

From the task directory, with the source archives in SRC as in [the measurement audit](../PROVENANCE.md), run

```bash
python authoring/astra-xhigh/repairpress.py
python authoring/astra-xhigh/loadreport.py
python authoring/astra-xhigh/illumination.py "$SRC"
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
