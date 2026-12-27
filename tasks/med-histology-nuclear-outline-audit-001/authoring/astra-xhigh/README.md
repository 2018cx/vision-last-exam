# GPT-6.3 Astra offline evaluation

**Trial 1 scored 0 with 99/100 valid selections.** Q041 was the sole disagreement. The model chose A and the rasterized source annotation is B. Items 80, 115 and 119 in the trajectory show the model isolating the bright gap along the lower boundary, comparing A with B and keeping A after downweighting the brightest pixels.

The error is local boundary discrimination. On Q041 the mean stain contrast and unoriented edge strength in `solution/reference.py` both favor A (0.5024 and 0.1719) over B (0.4872 and 0.1683). Robust inner/outer stain contrast and contour-normal gradient alignment both favor B (0.3535 and 0.1000) over A (0.2522 and 0.0848). These measurements reproduce the competing visual cues from the public crop. The verifier accepted the complete set of 100 uppercase choices and applied the stated all-correct rule.

| Trial | Image views | Submission | Verifier | Reward |
| --- | ---: | --- | --- | ---: |
| [1](trial-1/trajectory.jsonl) | 29 | [Answer](trial-1/answer.json) | [Report](trial-1/report.json) | [0](trial-1/reward.txt) |

## Protocol

Each trial started a fresh, ephemeral Codex CLI session with `gpt-6.3-astra`, reasoning effort `xhigh` and a 7,200-second limit. The Windows workspace contained the instruction and Dockerfile-staged public assets. Python packages were installed from the task's dependency list before the trial. Model inference ran through the host. The elevated Windows workspace sandbox ran commands as CodexSandboxOffline with firewall egress blocking, network access disabled and approvals set to never. Both preflight TCP connections on port 443 returned WSAEACCES (10013). Search, plugins, apps, saved memory and subagents were disabled. The trajectory records zero web searches.

The task source directory was denied to the offline account. A separate offline invocation of the task's Python evaluator scored the submitted files after the agent exited. Local reference and missing-output controls scored 1 and 0. The sampling rule was to stop after the first completed, valid zero or five passes. All scored attempts on this version are listed above.

Each trial directory includes `run.json` with CLI settings, timing, network probes, tool counts, scorer command and hashes. The trajectory lists completed public messages, tool calls, file changes and command results in event order. Host paths are normalized, command outputs are represented by length and SHA-256, and CLI startup notices are omitted. The root manifest hashes repository inputs. Each staged manifest records the actual trial bytes, including Windows line endings where applicable.

## Rescore trial 1

From the task directory, stage the public assets in `workspace/` using the Dockerfile layout. Copy the trial's submission into that directory and run the same evaluator.

```sh
mkdir -p logs workspace
cp authoring/astra-xhigh/trial-1/answer.json workspace/
python3 tests/evaluate.py --gt tests/gt.json --pred workspace/answer.json --reward logs/reward.txt --report logs/report.json
cat logs/reward.txt
```
