# GPT-6.3 Astra offline evaluation

**Trial 1 scored 0 with 331/332 observations and 23/24 exact fields.** All 332 tuples were distinct and the count matched the reference. The single substitution occurred in `field_11`, exposure 16. The submitted tuple was `[16, 0, -3, 23, -5]`. The archived source match (row 48568 in [source_matches.json](../source_matches.json)) is `[16, 4, -17, 14, -6]`.

The agent found two nearby lattice predictions, tested a local detector offset and chose lattice 0 after fitting the overlapping profiles (items 25, 35, 92 and 100). The measured centroid is (889.29084, 1631.58580) in full-detector coordinates. Holding the supplied calibration fixed and interpolating over 10,001 angles across exposure 16 gives a minimum distance to the candidate Miller indices of 0.01644 for lattice 4 at 13.47% of the exposure, versus 0.04501 for lattice 0 at 49.52%. At the midpoint alone, lattice 0 wins. This isolates a local indexing error under competing image and angular cues. The contributor-side calculation uses the orientation matrices and ray convention in `solution/field_index.py`.

**Trial 2 scored 1 with 332/332 observations.** It identified the same competing interpretations, then retained lattice 4 after an independent angular search using the supplied calibration (trial 2, items 39 and 46). A separate check of the original [DIALS table](https://zenodo.org/records/5569344) reproduced all 332 recorded source matches. Among indexed rows spanning exposure 16, the only observed centroid within five pixels of this peak is row 48568 at (889.17596, 1631.57311). The reference is the recorded index of the observed peak. Neither trial establishes the fraction of photons contributed by each lattice.

The original version with attached acquisition headers passed all five attempts. Its [baseline records](../baseline-0.1.0.json) describe a different input protocol. The runs below used the detached detector origins and unknown scan starts in version 0.2.0.

| Trial | Image views | Submission | Verifier | Reward |
| --- | ---: | --- | --- | ---: |
| [1](trial-1/trajectory.jsonl) | 1 | [Answer](trial-1/answer.json) | [Report](trial-1/report.json) | [0](trial-1/reward.txt) |
| [2](trial-2/trajectory.jsonl) | 0 | [Answer](trial-2/answer.json) | [Report](trial-2/report.json) | [1](trial-2/reward.txt) |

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
