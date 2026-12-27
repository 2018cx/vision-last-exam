# GPT-6.3 Astra offline evaluation

## Failure analysis

The submitted camera fit transfers four points to the wrong image coordinates. Q02 goes from P01 to P02. Q17, Q18 and Q21 go from P02 to P01. Their target errors are 0.534, 0.510, 0.567 and 0.740 pixels respectively, against a 0.5-pixel limit.

The error originates in the joint calibration and pose fit. The trajectory compares competing alignments of the sparse silhouette in P02 (item_169) and identifies rotation around the nearly circular P01 housing as a source of uncertainty (item_235). The estimated common principal-point offset was (6.07, 16.32) pixels. The annotated offsets are (4.069, 4.722) pixels. In P01 the fitted translation shifts by -7.361 mm along camera Y, with a rotation error vector of (0.848, -0.436, -0.181) degrees. The measured P04鈥揚05 distance constrains scale but leaves the orientation of the first part to be inferred from its rim and openings.

For Q21, cast the ray at (36, 101) through P02 and transfer its first hit into P01. The submitted cameras give a depth of 731.800 mm and a target of (73.262, 93.991). The annotated cameras give 732.392 mm and (72.555, 94.209). Both classify the point as occluded. Recasting all four disputed rays with the submitted intrinsics and poses reproduces their submitted first-hit depths and projections within 0.000001 mm in depth and 0.000001 pixels in projection. The discrepancy is in the recovered camera geometry. The visibility labels and the triangle intersection routine do not account for the failed checks.

To repeat the diagnostic, run `python solution/ray_answer.py environment/assets authoring/astra-xhigh/trial-1/answer.json recast.json` from the task directory and compare its rays to the trial submission and `tests/gt.json`.

| Trial | Image views | Submission | Verifier | Reward |
| --- | ---: | --- | --- | ---: |
| [1](trial-1/trajectory.jsonl) | 24 | [Answer](trial-1/answer.json) | [Report](trial-1/report.json) | [0](trial-1/reward.txt) |

## Protocol

Each trial started a fresh, ephemeral Codex CLI session with `gpt-6.3-astra`, reasoning effort `xhigh` and a 7,200-second limit. The Windows workspace contained the instruction and Dockerfile-staged public assets. Python packages were installed from the task's dependency list before the trial. Model inference ran through the host. The elevated Windows workspace sandbox ran commands as CodexSandboxOffline with firewall egress blocking, network access disabled and approvals set to never. Both preflight TCP connections on port 443 returned WSAEACCES (10013). Search, plugins, apps, saved memory and subagents were disabled. The trajectory records zero web searches.

Only the public task files were staged for the solver. A separate offline invocation of the task's Python evaluator scored the submitted files after the agent exited. This archive documents one selected failure on this version. The exported receipt and report were checked by rescoring the answer against the attached task files.

Each trial directory includes `run.json` with CLI settings, timing, network probes, tool counts, scorer command and hashes. The trajectory lists completed public messages, tool calls, file changes and command results in event order. Host paths are normalized, command outputs are represented by length and SHA-256, and CLI startup notices are omitted. The root manifest hashes the evaluation inputs. The display of the query range in the instruction was normalized to `Q01 through Q48` for publication. To reconstruct the evaluated instruction, replace that string once with the bytes `513031e996b3e383a6e5bd8c3438` (hex). The 48 IDs are listed individually in `queries.json`. The image files, query list and evaluator are identical. Each staged manifest records the actual trial bytes, including Windows line endings where applicable.

## Rescore trial 1

From the task directory, stage the public assets in `workspace/` using the Dockerfile layout. Copy the trial's submission into that directory and run the same evaluator.

```sh
mkdir -p logs workspace/assets
cp -R environment/assets/. workspace/assets/
cp authoring/astra-xhigh/trial-1/answer.json workspace/
python3 tests/evaluate.py workspace/answer.json tests/gt.json workspace/assets logs
cat logs/reward.txt
```
