# GPT-6.3 Astra offline evaluation

**Trial 1 scored 0. Only the area overlap on leaf 03 failed.** All three masks decoded at the required dimensions. Leaves 01 and 02 passed both checks. Leaf 03 met the 0.95 centerline Dice threshold (0.95884) but fell below the 0.90 area Dice threshold (0.87219).

The agent traced the network and refined widths from intensity gradients. Trajectory items 85, 155 and 205 record edge drift toward nearby dark patches, decisions about faint tips and a gap near a larger vein. The third mask covers 439,822 pixels inside the ROI versus 418,871 in the expert trace. Comparing the two binary masks inside that ROI gives 65,349 extra pixels and 44,398 missed pixels. Of these, 39,397 extra and 27,548 missed pixels lie within three pixels of the opposite mask, measured with Euclidean distance transforms. This localizes much of the disagreement to vein widths and edges. The centerline check tolerates small offsets while area Dice counts every mismatched pixel.

| Trial | Image views | Submission | Verifier | Reward |
| --- | ---: | --- | --- | ---: |
| [1](trial-1/trajectory.jsonl) | 103 | [Answer](trial-1/answer.json) | [Report](trial-1/report.json) | [0](trial-1/reward.txt) |

## Protocol

Each trial started a fresh, ephemeral Codex CLI session with `gpt-6.3-astra`, reasoning effort `xhigh` and a 7,200-second limit. The Windows workspace contained the instruction and Dockerfile-staged public assets. Python packages were installed from the task's dependency list before the trial. Model inference ran through the host. The elevated Windows workspace sandbox ran commands as CodexSandboxOffline with firewall egress blocking, network access disabled and approvals set to never. Both preflight TCP connections on port 443 returned WSAEACCES (10013). Search, plugins, apps, saved memory and subagents were disabled. The trajectory records zero web searches.

The task source directory was denied to the offline account. A separate offline invocation of the task's Python evaluator scored the submitted files after the agent exited. Local reference and missing-output controls scored 1 and 0. The sampling rule was to stop after the first completed, valid zero or five passes. All scored attempts on this version are listed above.

Each trial directory includes `run.json` with CLI settings, timing, network probes, tool counts, scorer command and hashes. The trajectory lists completed public messages, tool calls, file changes and command results in event order. Host paths are normalized, command outputs are represented by length and SHA-256, and CLI startup notices are omitted. The root manifest hashes repository inputs. Each staged manifest records the actual trial bytes, including Windows line endings where applicable.

## Rescore trial 1

The archived hashes refer to the original trial. All three submissions are grayscale PNGs with values 0 and 255. Rescoring with the stricter PNG check reproduces the same report.

From the task directory, stage the public assets in `workspace/` using the Dockerfile layout. Copy the trial's submission into that directory and run the same evaluator.

```sh
mkdir -p logs workspace
cp authoring/astra-xhigh/trial-1/answer.json workspace/
cp authoring/astra-xhigh/trial-1/*_mask.png workspace/
python3 tests/evaluate.py --config tests/config.json --workspace workspace --reward logs/reward.txt --report logs/report.json
cat logs/reward.txt
```
