# Local validation

Independent RGB-only reference: **52/52, reward 1**. GPT-6.1 Sol High: **1/3, observed pass rate 33.3%** (52/52, 51/52, 51/52). Complete answer JSONs, frozen verifier reports and input/scorer SHA-256 hashes are included here. Two failed runs chose a first-surface depth roughly 60 mm too shallow on Q04; original sensor depth was 702.7 mm and measured-pose CAD first hit was 698.98 mm. The independently solved reference and one blind run pass this query. See provenance/ray-provenance.json for the sensor cross-check.

From the task root, with NumPy, SciPy, and Pillow:

```bash
python solution/joint_fit.py environment/assets /tmp/poses.json
python solution/ray_answer.py environment/assets /tmp/poses.json /tmp/answer.json
python tests/evaluate.py /tmp/answer.json tests/gt.json environment/assets /tmp/verification
python tests/evaluate.py validation/sol-high-r2/answer.json tests/gt.json environment/assets /tmp/sol-r2
harbor trial start -p . -a oracle
```

Local reference and blind runs use the same frozen scoring code. The final command is the Harbor Oracle invocation.
