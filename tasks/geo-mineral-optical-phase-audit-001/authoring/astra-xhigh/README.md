# GPT-6.3 Astra offline evaluation

**Trial 2 scored 0 with 120/124 correct phase assignments. Trial 1 passed all 124.** The verifier accepted the second submission's structure and all required query IDs were present.

| Query | Trial 2 | Expert mask |
| --- | --- | --- |
| F01-Q002 | plagioclase | alkali feldspar |
| F01-Q014 | alkali feldspar | plagioclase |
| F03-Q010 | quartz | plagioclase |
| F04-Q005 | quartz | plagioclase |

The two F01 errors reverse the two feldspar classes. In trial 2, item 164 explicitly groups the bright grain at query 14 with nearby alkali feldspar anchors. Item 204 describes sensitivity to patch size. In both other fields the agent assigned quartz to a plagioclase point. All four wrong labels coincide with the nearest spatial anchor's class. This is consistent with local context influencing the decision, although the agent also compared optical measurements.

The multiview moment classifier and the optical-envelope nearest-neighbor classifier in `solution/reference.py` both recover the expert label at each of the four points. The trial resumed after a temporary workspace delay (items 176 and 196), completed image review and validated the saved answer (items 211 and 219). The errors are in phase identification.

| Trial | Image views | Submission | Verifier | Reward |
| --- | ---: | --- | --- | ---: |
| [1](trial-1/trajectory.jsonl) | 67 | [Answer](trial-1/answer.json) | [Report](trial-1/report.json) | [1](trial-1/reward.txt) |
| [2](trial-2/trajectory.jsonl) | 67 | [Answer](trial-2/answer.json) | [Report](trial-2/report.json) | [0](trial-2/reward.txt) |

## Protocol

Each trial started a fresh, ephemeral Codex CLI session with `gpt-6.3-astra`, reasoning effort `xhigh` and a 7,200-second limit. The Windows workspace contained the instruction and Dockerfile-staged public assets. Python packages were installed from the task's dependency list before the trial. Model inference ran through the host. The elevated Windows workspace sandbox ran commands as CodexSandboxOffline with firewall egress blocking, network access disabled and approvals set to never. Both preflight TCP connections on port 443 returned WSAEACCES (10013). Search, plugins, apps, saved memory and subagents were disabled. The trajectory records zero web searches.

The task source directory was denied to the offline account. A separate offline invocation of the task's Python evaluator scored the submitted files after the agent exited. Local reference and missing-output controls scored 1 and 0. The sampling rule was to stop after the first completed, valid zero or five passes. All scored attempts on this version are listed above.

Each trial directory includes `run.json` with CLI settings, timing, network probes, tool counts, scorer command and hashes. The trajectory lists completed public messages, tool calls, file changes and command results in event order. Host paths are normalized, command outputs are represented by length and SHA-256, and CLI startup notices are omitted. The root manifest hashes repository inputs. Each staged manifest records the actual trial bytes, including Windows line endings where applicable.

## Rescore trial 2

From the task directory, stage the public assets in `workspace/` using the Dockerfile layout. Copy the trial's submission into that directory and run the same evaluator.

```sh
mkdir -p logs workspace
cp authoring/astra-xhigh/trial-2/answer.json workspace/
python3 tests/evaluate.py --gt tests/gt.json --pred workspace/answer.json --reward logs/reward.txt --report logs/report.json
cat logs/reward.txt
```
