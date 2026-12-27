import json, pathlib, tempfile, subprocess, os
root=pathlib.Path(__file__).resolve().parents[1]
with tempfile.TemporaryDirectory() as td:
    ws=pathlib.Path(td)/"ws"; logs=pathlib.Path(td)/"logs"
    env=os.environ|{"VLE_WORKSPACE_DIR":str(ws),"VLE_LOG_DIR":str(logs)}
    subprocess.run(["bash",str(root/"solution/solve.sh")],env=env,check=True)
    f=ws/"answer.json"; orig=json.loads(f.read_text()); items=orig["items"]
    dump=lambda x:json.dumps(x,separators=(",",":"))
    val=dump(items); itemid="item_02"; item=dump(items[itemid]); encoded=dump(orig)
    cases={"oracle":(encoded,1),"reordered valid":(dump({"items":dict(reversed(list(items.items())))}),1),"empty":("{}",0),"malformed":("{",0),"missing":(None,0)}
    for k in ['items','items ',' items','it\\u0065ms','items\\t']:
        for order in ['first','last']:
            entries=[f'"{k}":null',f'"items":{val}']
            if order=='last': entries.reverse()
            cases[f'root:{k!r}:{order}']=('{'+','.join(entries)+'}',0)
    # collisions for keys nested at both levels
    for alias in ['item_02','item_02 ',' item_02','item_0\\u0032']:
        for order in ['first','last']:
            a=f'"{alias}":null'; b=f'"{itemid}":{item}'
            new=val.replace(b,(a+','+b) if order=='first' else (b+','+a),1)
            cases[f'mapping:{alias!r}:{order}']=('{"items":'+new+'}',0)
    for alias in ['point','point ',' point','poin\\u0074']:
        for order in ['first','last']:
            a=f'"{alias}":[0,0]'; b='"point":null'
            new=item.replace(b,(a+','+b) if order=='first' else (b+','+a),1)
            cases[f'field:{alias!r}:{order}']=(encoded.replace(item,new,1),0)
    cases["extra-nested-list duplicate"]= (encoded[:-1]+',"extra":[{"a":1,"a ":2}]}',0)
    cases["good missing point"]=(encoded.replace('"point":null','"unused":null',1),0)
    cases["good non-null point"]=(encoded.replace('"point":null','"point":[1,1]',1),0)
    passed=0
    for name,(data,expected) in cases.items():
        if data is None: f.unlink(missing_ok=True)
        else: f.write_text(data,encoding='utf-8')
        p=subprocess.run(['bash',str(root/'tests/test.sh')],env=env,capture_output=True,text=True)
        reward=logs/'reward.txt'; report=logs/'report.json'
        got=int(reward.read_text()) if reward.exists() else None
        ok=p.returncode==0 and got==expected and report.exists() and json.loads(report.read_text())["reward"]==expected
        passed+=ok
        print(("PASS" if ok else "FAIL"),name,"expect",expected,"get",got,"exit",p.returncode)
    print(f"SUMMARY {passed}/{len(cases)}")
    raise SystemExit(0 if passed==len(cases) else 1)
