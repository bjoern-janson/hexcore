"""Nonpublishing test against an already prepared, validated rollout candidate tree."""
import argparse, io, json, os, subprocess,tempfile, zipfile
from pathlib import Path
import validate_publication as v

def tests(repo,boot_parent,base):
    v.check(repo,boot_parent,base,v.REPOSITORY,v.BRANCH,False)
    T=v.tree(repo,base)
    newest=max(v.catalog(T)[0])
    def build(update):
        env=os.environ.copy()
        with tempfile.TemporaryDirectory() as d:
            env['GIT_INDEX_FILE']=str(Path(d)/'index')
            def git(*args,body=None):
                return subprocess.check_output(['git','-C',repo,*args],input=body,env=env)
            git('read-tree',base)
            for path,val in update.items():
                if val is None:git('update-index','--force-remove','--',path)
                else:
                    sha=git('hash-object','-w','--stdin',body=val).decode().strip()
                    git('update-index','--add','--cacheinfo','100644',sha,path)
            return git('write-tree','--missing-ok').decode().strip()
    def blocked(label,updates,reason,**override):
        try:
            v.check(repo,base,build(updates),override.get('repo',v.REPOSITORY),override.get('branch',v.BRANCH),override.get('force',False))
        except ValueError as e:
            assert reason in str(e),(label,str(e)); print('BLOCKED:',label);return
        raise AssertionError('unsafe publication accepted: '+label)
    L=v.content(repo,T,v.LEDGER); I=v.obj(repo,T,v.INTENT)
    F=v.content(repo,T,v.FRONTIER); E=v.catalog(T)[0][newest]+'/evidence.zip'
    blocked('delete historical evidence',{E:None},'removed')
    blocked('modify historical evidence',{E:b'replaced'},'historical')
    blocked('rewrite earlier ledger bytes',{v.LEDGER:b'Rewrite'},'non-append')
    blocked('duplicate existing ledger entry',{v.LEDGER:L+f'| {newest} | duplicate |\n'.encode()},'duplicate')
    blocked('invent ledger-only entry',{v.LEDGER:L+f'| {newest+1} | phantom |\n'.encode()},'unbacked')
    blocked('inconsistent generated frontier',{v.FRONTIER:F+b'hand-written\n'},'stale/generated')
    stale=dict(I,based_on_study=newest-1)
    blocked('stale frontier intent',{v.INTENT:json.dumps(stale).encode()},'stale frontier')
    blocked('wrong branch',{v.FRONTIER:F+b'x'},'unauthorized',branch='main')
    blocked('force target',{v.FRONTIER:F+b'x'},'unauthorized',force=True)
    blocked('unapproved infrastructure file',{v.I+'extra.py':b'x'},'unauthorized')
    folder=v.P+f'experiments/{newest+1}-synthetic'
    missing={folder+'/publication.json':b'{}',v.LEDGER:L+f'| {newest+1} | fixture |\n'.encode()}
    blocked('incomplete new evidence',missing,'incomplete new study')
    try:
        f=io.BytesIO()
        with zipfile.ZipFile(f,'w') as z:z.writestr('../outside','no')
        v.archive(f.getvalue(),b'',[])
    except ValueError as e:
        assert 'unsafe evidence' in str(e)
        print('BLOCKED: unsafe archive member')
    else:raise AssertionError('unsafe archive accepted')
    print('12 regression checks passed; no remote ref operation in this suite.')
if __name__=='__main__':
    a=argparse.ArgumentParser()
    for k in ('repo','boot-parent','candidate-tree'):a.add_argument('--'+k,required=True)
    k=a.parse_args();tests(k.repo,k.boot_parent,k.candidate_tree)
