# GPT-6.3 Astra offline evaluation

**Trial 1 scored 0 on the exact-match verifier.** The three normalized passages had 30/52, 24/68 and 9/62 edit errors respectively. The aggregate character error rate was 63/182 (34.62%). All three fields passed the structural checks. The verifier requires each normalized string to match in full.

The largest error was separating connected kana in passage 01. The model noted the joined strokes (items 50 and 140) and returned only 41 normalized characters for the 52-character reference. In passage 03 the model interpreted the repeated ingredient-preparation phrase as foam rising (item 82) and wrote 泡 twice where the annotated character is 渦 in both places. These differences survive the specified variant normalization. They also explain why the failure remains after the model checked the JSON and reread its draft (items 208 and 229).

The [regression controls](../validation/exact-match-controls.json) show that equivalent glyph forms pass while a single insertion, deletion or substitution in any of the three passages fails. The trial used the updated instruction and verifier.

| Trial | Image views | Submission | Verifier | Reward |
| --- | ---: | --- | --- | ---: |
| [1](trial-1/trajectory.jsonl) | 105 | [Answer](trial-1/answer.json) | [Report](trial-1/report.json) | [0](trial-1/reward.txt) |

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
