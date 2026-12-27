# GPT-6.3 Astra offline evaluation

## Serial-section correspondence

The original 168-check task passed all five offline Astra xhigh trials ([baseline records](../baseline-0.1.0.json)). Version 0.2.0 retains those checks and adds 18 full-stack links for distinct instances without intermediate prompts. The independent image-only reference passed 186/186. Changing one link yielded 185/186 and reward 0. Missing and malformed link records were rejected.

**Trial 3 scored 0 with 182/186 checks.** A single start-label error affected four landmarks on the same neurite. All 60 end labels, 48 pair decisions and 18 additional links were correct. The submission had the required schema and used valid local IDs.

| Landmark in field-3 | Section | Submitted start | Expert start | Correct end |
| --- | ---: | ---: | ---: | ---: |
| 4fa641d7087ab4 | 3 | 7551 | 29245 | 44023 |
| dd9355a6666389 | 6 | 7551 | 29245 | 44023 |
| bb93cd9a7ecefd | 9 | 7551 | 29245 | 44023 |
| 164be524cc7597 | 12 | 7551 | 29245 | 44023 |

The agent traced membrane boundaries with optical-flow checks (item_31 and item_133) and checked label membership and pair consistency (item_214). Those checks can succeed for a consistent assignment to a neighboring profile. All four source voxels belong to instance 103. Its start profile covers only 473 pixels near the lower image boundary and grows to 5,726 at the end. Start label 7551 belongs to instance 196, which touches instance 103 in section 3 and disappears from the crop by section 14. It cannot account for the final label 44023. This local tracing error propagated to every queried depth of instance 103.

The [selection ledger](../provenance/selection_ledger.json) records the original coordinates and endpoint remappings. I checked all six endpoint images, all 60 source voxels and all 18 bridge pairs against the SHA-256-verified expert training labels. Run `python authoring/provenance/audit_labels.py /path/to/train-labels.tif` from the task directory to repeat this check.

| Trial | Image views | Submission | Verifier | Reward |
| --- | ---: | --- | --- | ---: |
| [1](trial-1/trajectory.jsonl) | 77 | [Answer](trial-1/answer.json) | [Report](trial-1/report.json) | [1](trial-1/reward.txt) |
| [2](trial-2/trajectory.jsonl) | 69 | [Answer](trial-2/answer.json) | [Report](trial-2/report.json) | [1](trial-2/reward.txt) |
| [3](trial-3/trajectory.jsonl) | 92 | [Answer](trial-3/answer.json) | [Report](trial-3/report.json) | [0](trial-3/reward.txt) |

## Protocol

Each trial started a fresh, ephemeral Codex CLI session with `gpt-6.3-astra`, reasoning effort `xhigh` and a 7,200-second limit. The Windows workspace contained the instruction and Dockerfile-staged public assets. Python packages were installed from the task's dependency list before the trial. Model inference ran through the host. The elevated Windows workspace sandbox ran commands as CodexSandboxOffline with firewall egress blocking, network access disabled and approvals set to never. Both preflight TCP connections on port 443 returned WSAEACCES (10013). Search, plugins, apps, saved memory and subagents were disabled. The trajectory records zero web searches.

The task source directory was denied to the offline account. A separate offline invocation of the task's Python evaluator scored the submitted files after the agent exited. Local reference and missing-output controls scored 1 and 0. The evaluation allowed up to five independent attempts. Some trials overlapped while Windows sandbox operations were pending. Attempts already in progress were allowed to finish. All scored attempts on this version are listed above.

Each trial directory includes `run.json` with CLI settings, timing, network probes, tool counts, scorer command and hashes. The trajectory lists completed public messages, tool calls, file changes and command results in event order. Host paths are normalized, command outputs are represented by length and SHA-256, and CLI startup notices are omitted. The root manifest hashes repository inputs. Each staged manifest records the actual trial bytes, including Windows line endings where applicable.

## Rescore trial 3

From the task directory, stage the public assets in `workspace/` using the Dockerfile layout. Copy the trial's submission into that directory and run the same evaluator.

```sh
mkdir -p logs workspace
cp authoring/astra-xhigh/trial-3/answer.json workspace/
python3 tests/evaluate.py --gt tests/gt.json --pred workspace/answer.json --reward logs/reward.txt --report logs/report.json
cat logs/reward.txt
```
