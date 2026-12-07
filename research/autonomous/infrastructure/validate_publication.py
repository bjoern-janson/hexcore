#!/usr/bin/env python3
"""Read-only publication check for two actual Git trees. Does not publish or execute archives."""
import argparse, hashlib, io, json, re, stat, subprocess, sys, zipfile
from pathlib import PurePosixPath
P='research/autonomous/'
I=P+'infrastructure/'
REPOSITORY='bjoern-janson/hexcore'
BRANCH='autonomous-research'
BOOT='b40863e7fbf5049debdd767b954df9682a65679f'
INTENT=P+'FRONTIER-INTENT.json'
FRONTIER=P+'FRONTIER.md'
LEDGER=P+'LEDGER.md'
DEFEATS=P+'DEFEATS.md'
BOOT_FILES={I+x for x in ('README.md','validate_publication.py','prepare_candidate.py','publisher.js',
                         'ledger-reconciliation-2514-2558.json','FRONTIER-before-generator-2682.md','test_publication.py')}
BASE_MUTABLE={'README.md',P+'SYNTHESIS.md',FRONTIER,LEDGER,DEFEATS}
NEW_STUDY=re.compile(r'^research/autonomous/experiments/(\d{3,5})-([a-z0-9][a-z0-9-]*)/([^/]+)$')
NEW_CON=re.compile(r'^research/autonomous/consolidations/(\d{3,5})(?:\.md|-[a-zA-Z0-9][a-zA-Z0-9_.-]*)$')
ROW=re.compile(rb'^\|\s*(\d{3,5})(?=\s*(?:\||\xc2\xb7))',re.M)
SHA1=re.compile(r'[a-f0-9]{40}')
SHA256=re.compile(r'[a-f0-9]{64}')
def require(ok, msg):
    if not ok: raise ValueError(msg)
def git(repo,*args):
    return subprocess.check_output(['git','-C',repo,*args])
def tree(repo,oid):
    require(bool(SHA1.fullmatch(oid)), 'bad object id')
    result={}
    for record in git(repo,'ls-tree','-rz','--full-tree',oid).split(b'\0'):
        if not record: continue
        meta,name=record.split(b'\t',1)
        mode,kind,sha=meta.decode('ascii').split()
        result[name.decode('utf-8')]=(mode,kind,sha)
    return result
def content(repo,tr,path):
    require(path in tr, f'missing: {path}')
    mode,kind,sha=tr[path]
    require((mode,kind)==('100644','blob'), f'not a regular publication blob: {path}')
    return git(repo,'cat-file','blob',sha)
def obj(repo,tr,path):return json.loads(content(repo,tr,path))
def catalog(tr):
    docs={}; cons={}
    for p in tr:
        z=NEW_STUDY.fullmatch(p)
        if z and z[3]=='publication.json':
            i=int(z[1])
            require(i not in docs,f'duplicate study id {i}')
            docs[i]=p.rsplit('/',1)[0]
        if p.startswith(P+'consolidations/') and re.fullmatch(r'\d{3,5}\.md',p.rsplit('/',1)[1]):
            i=int(p.rsplit('/',1)[1][:-3])
            require(i not in cons,f'duplicate consolidation {i}')
            cons[i]=p
    return docs,cons
def integer(x):return type(x) is int
def line(x):
    return isinstance(x,str) and x==x.strip() and x and len(x)<=1000 and not set(x).intersection('\r\n\x00')
def nav(repo,tr):
    docs,cons=catalog(tr)
    newest=max(docs); folder=docs[newest];latest=max(cons)
    pending=newest%10==0 and latest==newest//10-1
    s=obj(repo,tr,INTENT)
    want=set(('schema','based_on_study','next_kind','next_number','summary','next_task'))
    require(isinstance(s,dict) and set(s)==want and s['schema']==1,'frontier-intent schema')
    expected=('consolidation',newest//10) if pending else ('study',newest+1)
    require(integer(s['based_on_study']) and s['based_on_study']==newest and integer(s['next_number']) and
            (s['next_kind'],s['next_number'])==expected,'stale frontier intent or incorrect next step')
    require(line(s['summary']) and line(s['next_task']),'frontier intent requires bounded single-line summary and next task')
    meta=obj(repo,tr,folder+'/publication.json')
    require(meta.get('ident')==newest and isinstance(meta.get('bundle_sha256'),str) and SHA256.fullmatch(meta['bundle_sha256']),'latest publication id/hash')
    name=folder.rsplit('/',1)[1]
    require(folder+'/evidence.zip' in tr,'latest study evidence missing')
    return (f'# Research frontier\n\n'
            f'Generated from canonical publication records and [frontier intent](FRONTIER-INTENT.json).\n\n'
            f'- Latest study: [{newest}](experiments/{name}/)\n'
            f'- Latest consolidation: [{latest}](consolidations/{latest}.md)\n'
            f'- Latest evidence SHA-256: `{meta["bundle_sha256"]}`\n\n'
            f'{s["summary"]}\n\n'
            f'**Next {s["next_kind"]} {s["next_number"]}:** {s["next_task"]}\n').encode()
def archive(b,protocol,signoff):
    with zipfile.ZipFile(io.BytesIO(b)) as z:
        records=z.infolist(); names=[v.filename for v in records]
        require(len(names)==len(set(names)) and sum(v.file_size for v in records)<=64<<20,'duplicate or oversized archive')
        for v in records:
            p=PurePosixPath(v.filename)
            require(not p.is_absolute() and '..' not in p.parts and '\\' not in v.filename and
                    not any(ord(ch)<32 for ch in v.filename) and
                    not (p.parts and ':' in p.parts[0]) and
                    not stat.S_ISLNK(v.external_attr>>16),'unsafe evidence member')
        protocols=[v for v in names if PurePosixPath(v).name=='PROTOCOL.md']
        require(len(protocols)==1 and z.read(protocols[0])==protocol,'frozen protocol bytes mismatch')
        require(any(PurePosixPath(v).name in ('replay.sh','run.sh','verify.py') for v in names),'archive has no verification entrypoint')
        require(z.testzip() is None,'damaged archived member')
        pc=protocols[0].rsplit('/',1)[0]+'/' if '/' in protocols[0] else ''
        require(all(pc+entry in names for entry in signoff),'structured source/raw verification references missing in archive')
def new_publication(repo,tr,folder,ident):
    for n in ('README.md','PROTOCOL.md','evidence.zip','publication.json','checks.json'):
        require(folder+'/'+n in tr,f'incomplete new study {ident}: {n}')
    meta=obj(repo,tr,folder+'/publication.json')
    b=content(repo,tr,folder+'/evidence.zip')
    f=content(repo,tr,folder+'/PROTOCOL.md')
    require(meta.get('ident')==ident and folder.endswith(f'-{meta.get("slug")}'),'publication path/identity mismatch')
    require(meta.get('bytes')==len(b) and meta.get('bundle_sha256')==hashlib.sha256(b).hexdigest(),'bundle integrity mismatch')
    require(bool(meta.get('entrypoint')) and bool(meta.get('replay')) and line(meta.get('verdict')),'missing replay or bounded verdict')
    facts=obj(repo,tr,folder+'/checks.json')
    names={'schema','comparators','defeat_condition','source','raw_results','verification'}
    require(isinstance(facts,dict) and set(facts)==names and facts['schema']==1,'study check record schema')
    cs=facts['comparators']
    require(isinstance(cs,list) and cs and all(line(x) for x in cs) and len(cs)==len(set(cs)),'missing/duplicate comparator records')
    require(line(facts['defeat_condition']),'missing defeat-condition record')
    refs=[]
    for k in ('source','raw_results','verification'):
        values=facts[k]
        require(isinstance(values,list) and values and all(isinstance(z,str) and z.strip() for z in values),'empty evidence reference '+k)
        refs.extend(values)
    archive(b,f,refs)
def check(repo,base,candidate,repository,branch,force):
    require(repository==REPOSITORY and branch==BRANCH and force is False,'unauthorized repository/ref or force')
    before,after=tree(repo,base),tree(repo,candidate)
    bdocs,bcons=catalog(before); docs,cons=catalog(after)
    init=boot_mode=INTENT not in before
    if boot_mode:require(base==BOOT,'bootstrap allowed only on reconciled pinned parent')
    changed={p for p in before.keys()|after.keys() if before.get(p)!=after.get(p)}
    require(changed,'no publication changes')
    new_id=set(docs)-set(bdocs)
    new_con=set(cons)-set(bcons)
    allowed_boot=BOOT_FILES|{INTENT}
    for path in changed:
        require(path in after and after[path][0:2]==('100644','blob'),f'removed or nonregular path: {path}')
        es=NEW_STUDY.fullmatch(path); ec=NEW_CON.fullmatch(path)
        if path in before:
            require(path in (BASE_MUTABLE|{INTENT}),f'historical or unauthorized modification: {path}')
            if path in (LEDGER,DEFEATS):
                require(content(repo,after,path).startswith(content(repo,before,path)),f'non-append ledger/defeat change: {path}')
        elif boot_mode: require(path in allowed_boot,f'unauthorized bootstrap file: {path}')
        else:
            require((es and int(es[1]) in new_id) or (ec and int(ec[1]) in new_con),f'unauthorized new path: {path}')
    if init:
        require(not new_id and not new_con and BOOT_FILES<=changed,'bootstrap must not publish research or omit gate components')
        require(content(repo,after,I+'FRONTIER-before-generator-2682.md')==content(repo,before,FRONTIER),'historical frontier not preserved')
    require(set(bdocs)<=set(docs) and set(bcons)<=set(cons),'removed publication number')
    maximum=max(docs)
    require(set(docs)==set(range(1,maximum+1)),'missing numbered study')
    ld=[int(x) for x in ROW.findall(content(repo,after,LEDGER))]
    require(len(ld)==len(set(ld)) and set(ld)==set(docs),'missing, duplicate or unbacked ledger row')
    if init:
        d0=[int(x) for x in ROW.findall(content(repo,before,LEDGER))]
        require(ld[:len(d0)]==d0 and ld[len(d0):]==list(range(2514,2559)),'wrong historical reconciliation')
        rec=obj(repo,after,I+'ledger-reconciliation-2514-2558.json')
        require(rec['parent']==base and [x['study'] for x in rec['items']]==list(range(2514,2559)),'reconciliation provenance scope')
        for x in rec['items']:
            require(x['path']==docs[x['study']] and set(x['git_blobs'])=={'README.md','PROTOCOL.md','publication.json','evidence.zip'} and
                    all(after[x['path']+'/'+f][2]==sha for f,sha in x['git_blobs'].items()),'reconciliation refs mismatch')
    want=maximum//10
    valid=set(range(1,want+1))
    require(set(cons)==valid or maximum%10==0 and set(cons)==valid-{want},'missing/extra consolidation')
    for ident in new_id:new_publication(repo,after,docs[ident],ident)
    for n in new_con:
        q=P+f'consolidations/{n}-'
        for f in ('github-pins.json','replay.txt','latent-protocol.md','latent-raw.json','latent-check.txt'):
            content(repo,after,q+f)
        manifest=obj(repo,after,q+'github-pins.json')
        items=manifest['files'];evidence=[]
        for x in items:
            p=x['path']
            require(p in after and x['git_blob_sha1']==after[p][2],f'consolidation evidence pin mismatch {p}')
            if p.endswith('/evidence.zip'):evidence.append(p)
        expected={docs[i]+'/evidence.zip' for i in range(10*n-9,10*n+1)}
        require(len(evidence)==10 and set(evidence)==expected,'wrong consolidation span')
    require(content(repo,after,FRONTIER)==nav(repo,after),'stale/generated frontier mismatch')
    return {'latest_study':maximum,'latest_consolidation':max(cons),'changed':len(changed),'bootstrap':boot_mode}
def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('mode',choices=('check','render'))
    parser.add_argument('--repo',required=True)
    parser.add_argument('--tree',required=True)
    parser.add_argument('--base')
    parser.add_argument('--repository',default='')
    parser.add_argument('--branch',default='')
    parser.add_argument('--force',action='store_true')
    a=parser.parse_args()
    try:
        if a.mode=='render': sys.stdout.buffer.write(nav(a.repo,tree(a.repo,a.tree)))
        else: print(json.dumps(check(a.repo,a.base,a.tree,a.repository,a.branch,a.force),sort_keys=True))
    except (ValueError,TypeError,KeyError,AttributeError,OSError,zipfile.BadZipFile,RuntimeError,subprocess.CalledProcessError) as e:
        print(f'Publication blocked: {e}',file=sys.stderr);sys.exit(2)
if __name__=='__main__':main()
