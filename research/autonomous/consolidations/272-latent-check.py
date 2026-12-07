import json,pathlib,sys
D=json.loads(pathlib.Path(sys.argv[2]).read_text())
for name,rows in D.items():
    seen=set()
    for due,origin,locked,b,g,gain,loss in rows:
        key=(due,origin,locked);assert key not in seen;seen.add(key)
        # For (1,1), one-tick gains need accepted co-motion on both possible
        # branches. An anchored loan instead removes one prior viable arrangement.
        assert [b,g,gain,loss]==([4,4,0,0] if due==2 else [3,2,0,1] if locked else [3,4,1,0])
        assert g-b==gain-loss
    assert len(seen)==8
    print(name,'checked eight paired scopes:',*(sum(v[i] for v in rows) for i in range(3,7)))
