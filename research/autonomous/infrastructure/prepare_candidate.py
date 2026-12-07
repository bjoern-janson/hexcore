#!/usr/bin/env python3
"""Stage and seal a Git candidate in a disposable local cache; no network writes."""
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import subprocess
import sys
import tempfile
import validate_publication as gate

REMOTE='https://github.com/bjoern-janson/hexcore'
CACHE=Path('/tmp/hexcore-native-publication-git')
def execute(path):
    plan=json.loads(Path(path).read_text())
    base=plan['base']; expected_tree=plan['base_tree']
    gate.require(gate.SHA1.fullmatch(base) and gate.SHA1.fullmatch(expected_tree),'invalid parent identity')
    gate.require(isinstance(plan['files'],dict) and plan['files'],'nonempty publication mapping required')
    gate.require(gate.FRONTIER not in plan['files'],'provide structured FRONTIER-INTENT.json; frontier is generated')
    gate.require(gate.INTENT in plan['files'],'frontier intent required for every publication')
    CACHE.mkdir(parents=True,exist_ok=True)
    env={**os.environ,'GIT_TERMINAL_PROMPT':'0','GIT_OPTIONAL_LOCKS':'0'}
    def cmd(*args,body=None):
        return subprocess.check_output(['git','-C',str(CACHE),*args],input=body,env=env)
    if not (CACHE/'.git').is_dir():
        cmd('init','-q')
        cmd('remote','add','origin',REMOTE)
    gate.require(cmd('remote','get-url','origin').decode().strip()==REMOTE,'wrong Git object source')
    cmd('config','remote.origin.promisor','true')
    cmd('config','remote.origin.partialclonefilter','blob:none')
    try: have=cmd('rev-parse','--verify',base+'^{commit}').decode().strip()==base
    except subprocess.CalledProcessError:have=False
    if not have:
        cmd('-c','remote.origin.promisor=true','-c','remote.origin.partialclonefilter=blob:none','fetch','--depth=1',
            '--filter=blob:none','--no-tags','origin',f'refs/heads/{gate.BRANCH}:refs/remotes/origin/{gate.BRANCH}')
    gate.require(cmd('rev-parse',base+'^{tree}').decode().strip()==expected_tree,'remote/local expected base tree mismatch')

    with tempfile.TemporaryDirectory(prefix='hexcore-publication-index-') as d:
        env['GIT_INDEX_FILE']=str(Path(d)/'index')
        cmd('read-tree',base)
        files={}
        def add(remote,local):
            pure=PurePosixPath(remote)
            gate.require(str(pure)==remote and not pure.is_absolute() and '..' not in pure.parts and
                         not any(c in remote for c in '\\\x00\t\n\r') and
                         all(part not in ('.git','.github') for part in pure.parts),f'invalid path: {remote}')
            when=Path(local)
            gate.require(when.is_file() and not when.is_symlink(),f'nonregular staged source for {remote}')
            b=when.read_bytes()
            sha=cmd('hash-object','-w','--stdin',body=b).decode().strip()
            cmd('update-index','--add','--cacheinfo','100644',sha,remote)
            files[remote]={'local':str(when.resolve()),'sha':sha,'bytes':len(b)}
        for remote,local in plan['files'].items():add(remote,local)
        t=cmd('write-tree','--missing-ok').decode().strip()
        n=gate.nav(str(CACHE),gate.tree(str(CACHE),t))
        generated=Path(path).with_suffix('.frontier.md')
        generated.write_bytes(n)
        add(gate.FRONTIER,generated)
        t=cmd('write-tree','--missing-ok').decode().strip()
        gate.check(str(CACHE),base,t,gate.REPOSITORY,gate.BRANCH,False)
        b,c=gate.tree(str(CACHE),base),gate.tree(str(CACHE),t)
        delta={k:('modified' if k in b else 'added') for k in c if b.get(k)!=c.get(k)}
        gate.require(set(delta)<=set(files),'tree merged an unintended staged file')
        return dict(tree=t,files={k:files[k] for k in delta},delta=delta)
if __name__=='__main__':
    try:print(json.dumps(execute(sys.argv[1]),sort_keys=True))
    except (ValueError,TypeError,KeyError,AttributeError,OSError,RuntimeError,subprocess.CalledProcessError) as e:
        print(f'Publication preparation blocked: {e}',file=sys.stderr);sys.exit(2)
