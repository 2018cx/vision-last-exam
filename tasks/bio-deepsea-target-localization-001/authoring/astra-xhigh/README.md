# GPT-6.3 Astra offline evaluation

## Survey registration and localization

Five independent trials passed version 1.0.0 with the images already attached to timestamps ([baseline records](../baseline-1.0.0.json)). Version 1.1.0 separates the clock from the 30 benthic survey images. A solver must reconstruct their order and localize 34 anchored targets at 166 checkpoints. The original box and visibility criteria are unchanged.

**Trial 1 scored 0 with 195/196 checks.** All 30 assignments, all visibility decisions and 165/166 localization checks passed. The submission had the correct schema. The only missed check was the horizontal center of AT06 at A18.

The agent used seafloor motion for registration (item_23), marked the lower white portion of the profile (item_49), and explicitly noted overlap with AT03 (item_62). In [the original rows](../provenance/source_records.json) for BD frame 271, the two track IDs are 13 and 510. Their boxes overlap substantially. The AT06 prediction extended 27 pixels too far left into the region also covered by AT03, while the right edge was within 3.36 pixels of the annotation. This made the box too wide and displaced its center toward AT03. The evidence supports an error in separating overlapping extents. It does not establish an identity swap.

| A18, AT06 | Left | Top | Width | Height | Center x |
| --- | ---: | ---: | ---: | ---: | ---: |
| Expert | 1092 | 660 | 48.86 | 51.36 | 1116.43 |
| Trial 1 | 1065 | 651 | 72.5 | 59 | 1101.25 |

IoU was 0.5042 against a minimum of 0.50. The vertical center missed by 5.18 px against a 12.84 px tolerance. The horizontal error of 15.18 px exceeded the allowed 12.215 px. The public-input reference recovered this box at IoU 0.6330 with horizontal error 5.75 px and passed all 196 checks. Swapping two correct image assignments alone left 194/196 and scored zero.

**Trial 2 scored 1 with 196/196 checks.** On the same AT06 frame the predicted horizontal center was 1104.50, an error of 11.93 px. This was only 0.285 px inside the threshold. The two trials illustrate sensitivity to the extent of this overlapping target.

| Trial | Image views | Submission | Verifier | Reward |
| --- | ---: | --- | --- | ---: |
| [1](trial-1/trajectory.jsonl) | 74 | [Answer](trial-1/answer.json) | [Report](trial-1/report.json) | [0](trial-1/reward.txt) |
| [2](trial-2/trajectory.jsonl) | 60 | [Answer](trial-2/answer.json) | [Report](trial-2/report.json) | [1](trial-2/reward.txt) |

## Protocol

Each trial started a fresh, ephemeral Codex CLI session with `gpt-6.3-astra`, reasoning effort `xhigh` and a 7,200-second limit. The Windows workspace contained the instruction and Dockerfile-staged public assets. Python packages were installed from the task's dependency list before the trial. Model inference ran through the host. The elevated Windows workspace sandbox ran commands as CodexSandboxOffline with firewall egress blocking, network access disabled and approvals set to never. Both preflight TCP connections on port 443 returned WSAEACCES (10013). Search, plugins, apps, saved memory and subagents were disabled. The trajectory records zero web searches.

The task source directory was denied to the offline account. A separate offline invocation of the task's Python evaluator scored the submitted files after the agent exited. Local reference and missing-output controls scored 1 and 0. The evaluation allowed up to five independent attempts. Some trials overlapped while Windows sandbox operations were pending. Attempts already in progress were allowed to finish. All scored attempts on this version are listed above.

Each trial directory includes `run.json` with CLI settings, timing, network probes, tool counts, scorer command and hashes. The trajectory lists completed public messages, tool calls, file changes and command results in event order. Host paths are normalized, command outputs are represented by length and SHA-256, and CLI startup notices are omitted. The root manifest hashes repository inputs. Each staged manifest records the actual trial bytes, including Windows line endings where applicable.

## Rescore trial 1

From the task directory, stage the public assets in `workspace/` using the Dockerfile layout. Copy the trial's submission into that directory and run the same evaluator.

```sh
mkdir -p logs workspace
cp authoring/astra-xhigh/trial-1/answer.json workspace/
python3 tests/evaluate.py --gt tests/gt.json --pred workspace/answer.json --reward logs/reward.txt --report logs/report.json
cat logs/reward.txt
```
