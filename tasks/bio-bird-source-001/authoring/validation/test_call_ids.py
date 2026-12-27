#!/usr/bin/env python3
"""Exercise the task's evaluator CLI on oracle, Nop, and malformed predictions."""
import copy
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

TASK = Path(__file__).resolve().parents[2]


def oracle():
    # The bundled solution writes this exact JSON payload via a shell heredoc.
    script = (TASK / "solution/solve.sh").read_text(encoding="utf-8")
    return json.loads(script.split("<<'EOF'", 1)[1].split("\n", 1)[1].rsplit("\nEOF", 1)[0])


def cases():
    answer = oracle()
    first = answer["calls"][0]
    opposite = "left" if first["caller"] == "right" else "right"
    conflict = {**first, "caller": opposite}

    def replace_id(cid):
        obj = copy.deepcopy(answer)
        obj["calls"][0]["call_id"] = cid
        return obj

    yield "oracle", answer, 1
    yield "nop", None, 0
    yield "reversed valid IDs", {"calls": list(reversed(answer["calls"]))}, 1
    yield "incorrect caller", {"calls": [conflict] + answer["calls"][1:]}, 0
    yield "conflict first", {"calls": [conflict] + answer["calls"]}, 0
    yield "conflict last", {"calls": answer["calls"] + [conflict]}, 0
    yield "redundant duplicate", {"calls": answer["calls"] + [first]}, 0
    yield "bool ID", replace_id(True), 0
    yield "fractional ID", replace_id(1.9), 0
    yield "string ID", replace_id("1"), 0
    yield "float ID", replace_id(1.0), 0
    yield "null ID", replace_id(None), 0
    yield "unknown ID", replace_id(13), 0
    yield "missing row", {"calls": answer["calls"][1:]}, 0
    yield "extra malformed row", {"calls": answer["calls"] + [None]}, 0
    yield "extra incomplete row", {"calls": answer["calls"] + [{"call_id": 1}]}, 0
    yield "extra unknown row", {"calls": answer["calls"] + [{"call_id": 13, "caller": "left"}]}, 0
    yield "invalid JSON shape", [], 0

    # Serialize as raw JSON: dictionaries cannot represent duplicate keys.
    valid = json.dumps(answer, separators=(",", ":"))
    calls = json.dumps(answer["calls"], separators=(",", ":"))
    first_caller = json.dumps(first["caller"])
    bad_caller = json.dumps(opposite)

    def both_orders(name, a, b, render):
        for suffix, (left, right) in enumerate(((a, b), (b, a)), 1):
            yield f"{name} order {suffix}", render(left + "," + right), 0

    yield from both_orders("duplicate root calls", '"calls":null', '"calls":' + calls,
                           lambda pair: "{" + pair + "}")
    yield from both_orders("whitespace root calls", '"calls ":null', '"calls":' + calls,
                           lambda pair: "{" + pair + "}")
    yield from both_orders("duplicate ID", '"call_id":2', '"call_id":1',
                           lambda pair: valid.replace('"call_id":1', pair, 1))
    yield from both_orders("whitespace ID", '" call_id\\t":2', '"call_id":1',
                           lambda pair: valid.replace('"call_id":1', pair, 1))
    yield from both_orders("duplicate caller", '"caller":' + bad_caller, '"caller":' + first_caller,
                           lambda pair: valid.replace('"caller":' + first_caller, pair, 1))
    yield from both_orders("whitespace caller", '"caller ":' + bad_caller, '"caller":' + first_caller,
                           lambda pair: valid.replace('"caller":' + first_caller, pair, 1))
    yield from both_orders("deep ignored duplicate", '"x":1', '"x":2',
                           lambda pair: valid[:-1] + ',"meta":{"nested":[{' + pair + '}]}}')
    yield from both_orders("deep ignored whitespace", '"x ":1', '" x":2',
                           lambda pair: valid[:-1] + ',"meta":{"nested":[{' + pair + '}]}}')
    yield from both_orders("escape equivalent key", '"\\u0063alls":null', '"calls":' + calls,
                           lambda pair: "{" + pair + "}")
    yield from both_orders("surrogate key diagnostic", '"\\ud800":1', '"\\ud800 ":2',
                           lambda pair: valid[:-1] + ',"meta":{' + pair + '}}')
    yield "same keys on independent objects", valid[:-1] + ',"meta":{"call_id":2}}', 1


def evaluate(task, answer):
    with tempfile.TemporaryDirectory() as d:
        temp = Path(d)
        pred = temp / "answer.json"
        reward = temp / "reward.txt"
        report = temp / "report.json"
        if answer is not None:
            pred.write_text(answer if isinstance(answer, str) else json.dumps(answer), encoding="utf-8")
        run = subprocess.run([
            sys.executable, str(task / "tests/evaluate.py"),
            "--gt", str(task / "tests/gt.json"), "--pred", str(pred),
            "--reward", str(reward), "--report", str(report),
        ], capture_output=True, text=True, encoding="utf-8")
        if run.returncode:
            raise AssertionError(run.stdout + run.stderr)
        actual = int(reward.read_text(encoding="utf-8").strip())
        assert json.loads(report.read_text(encoding="utf-8"))["reward"] == actual
        return actual


class CallIDs(unittest.TestCase):
    def test_predictions(self):
        for name, answer, expected in cases():
            with self.subTest(case=name):
                self.assertEqual(evaluate(TASK, answer), expected)


if __name__ == "__main__":
    unittest.main()
