#!/usr/bin/env python3
"""Reproduce RPM type and inclusive-boundary controls through the frozen entrypoint."""
from decimal import Decimal
import json
import os
from pathlib import Path
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]


def main():
    gt = json.loads((ROOT / 'tests/gt.json').read_text(), parse_float=Decimal)
    env = os.environ.copy()
    with tempfile.TemporaryDirectory() as tmp:
        workspace, logs = Path(tmp) / 'workspace', Path(tmp) / 'logs'
        workspace.mkdir()
        env.update(VLE_WORKSPACE_DIR=str(workspace), VLE_LOG_DIR=str(logs))
        subprocess.run(['bash', str(ROOT / 'solution/solve.sh')], env=env, check=True)
        answer = (workspace / 'answer.json').read_text()
        cases = [('oracle', answer, 1), ('missing', None, 0)]
        for wid, ref in gt['stroke_rpms'].items():
            def replace(r):
                oracle = json.loads(answer)
                oracle['stroke_rpms'][wid] = '<RPM>'
                return json.dumps(oracle).replace('"<RPM>"', r)
            tol = gt['rpm_rel_tol']
            lo, hi = ref * (1-tol), ref * (1+tol)
            for label, value, reward in [('lower',lo,1),('upper',hi,1),('lower-inside',lo+Decimal('0.0000001'),1),('upper-inside',hi-Decimal('0.0000001'),1),('lower-outside',lo-Decimal('0.0000001'),0),('upper-outside',hi+Decimal('0.0000001'),0),('integer',int(ref),1),('exp',f'{ref}e0',1)]:
                cases.append((f'{wid}/{label}', replace(str(value)), reward))
            for label,r in [('plain-string',json.dumps(str(ref))),('underscore-leading',json.dumps('_'+str(ref))),('underscore-inner',json.dumps(str(ref).replace('.', '_.'))),('space-string',json.dumps(f' {ref} ')),('boolean','true'),('null','null'),('list','[]'),('mapping','{}'),('NaN','NaN'),('Infinity','Infinity'),('oversize','1e999')]:
                cases.append((f'{wid}/{label}', replace(r),0))
        for label,value,expected in [('valid-order',5,1),('string-order','5',0),('fractional-order',5.9,0),('floating-order',5.0,0),('boolean-order',True,0),('wrong-order',4,0)]:
            b=json.loads(answer); b['clicks_per_revolution']=value; cases.append((label,json.dumps(b),expected))
        failures=[]
        for label,pred,expected in cases:
            p=workspace/'answer.json'
            if pred is None: p.unlink(missing_ok=True)
            else: p.write_text(pred)
            result=subprocess.run(['bash',str(ROOT/'tests/test.sh')],env=env,capture_output=True,text=True)
            reward_file=logs/'reward.txt'; report_file=logs/'report.json'
            actual=int(reward_file.read_text()) if reward_file.exists() else None
            report=json.loads(report_file.read_text()) if report_file.exists() else {}
            if result.returncode or actual != expected or report.get('reward') != expected:
                failures.append((label,expected,actual,result.returncode))
        print(f'{len(cases)-len(failures)}/{len(cases)} pass; failures={failures}')
        if failures: raise SystemExit(1)

if __name__=='__main__': main()
