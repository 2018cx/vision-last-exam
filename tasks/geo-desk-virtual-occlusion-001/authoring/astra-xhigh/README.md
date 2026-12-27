# GPT-6.3 Astra offline evaluation

**GPT-6.3 Astra xhigh scored reward = 0.** The verifier recorded 344/345 checks. The failed check was the image-plane projection of Q106.

Q106 is in the reference image. Its marker is F + 0.75 (O - L). The other cameras constrain the anchor depths through parallax, but no cross-view pose transform enters this final projection. The submitted pixel was (499.0860, 322.5894) and the measured projection was (499.3544, 317.4200). Almost all of the 5.1764-pixel error is vertical. The submitted marker depth, computed as surface depth minus clearance, was 0.728937 against 0.745487. This difference is consistent with sensitivity to the reconstructed relative depths and lens model. The agent flagged the depth sensitivity of Q106 in item 167 and revisited the object outlines before saving the result. The independent RGB reference has a 3.8436-pixel error or less on this ray.

The fixed target uses the median of all available registered depth observations per anchor. Running `python authoring/reproduction/sensitivity.py` from the task root reproduces the target and reports the shift when each sensor frame is omitted in turn. The maximum leave-one-frame-out displacement was 2.435 pixels. The verifier uses the full-sample median.

| Trial | Image views | Submission | Verifier | Reward |
| --- | ---: | --- | --- | ---: |
| [1](trial-1/trajectory.jsonl) | 37 | [Answer](trial-1/answer.json) | [Report](trial-1/report.json) | [0](trial-1/reward.txt) |

## Protocol

Each trial started a fresh, ephemeral Codex CLI session with `gpt-6.3-astra`, reasoning effort `xhigh` and a 7,200-second limit. The Windows workspace contained the instruction and Dockerfile-staged public assets. Python packages were installed from the task's dependency list before the trial. Model inference ran through the host. The elevated Windows workspace sandbox ran commands as CodexSandboxOffline with firewall egress blocking, network access disabled and approvals set to never. Both preflight TCP connections on port 443 returned WSAEACCES (10013). Search, plugins, apps, saved memory and subagents were disabled. The trajectory records zero web searches.

Only the public task files were staged for the solver. A separate offline invocation of the task's Python evaluator scored the submitted files after the agent exited. Local reference and missing-output controls scored 1 and 0. This archive documents one selected failure on this version. The exported receipt and report were checked by rescoring the answer against the attached task files.

Each trial directory includes `run.json` with CLI settings, timing, network probes, tool counts, scorer command and hashes. The trajectory lists completed public messages, tool calls, file changes and command results in event order. Host paths are normalized, command outputs are represented by length and SHA-256, and CLI startup notices are omitted. The root manifest hashes repository inputs. Each staged manifest records the actual trial bytes, including Windows line endings where applicable.

## Rescore trial 1

From the task directory, stage the public assets in `workspace/` using the Dockerfile layout. Copy the trial's submission into that directory and run the same evaluator.

```sh
mkdir -p logs workspace
cp authoring/astra-xhigh/trial-1/answer.json workspace/
python3 tests/evaluate.py tests/gt.json workspace/answer.json logs/reward.txt logs/report.json
cat logs/reward.txt
```
