"""Stage immutable GitHub download snapshots without changing the working tree.

Run from apex after tools/package13.py, using the existing release branch.
Pass --push only when approved for publication. Refuse to replace a tag.
"""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import zipfile

ROOT=Path(__file__).resolve().parents[2]
REPO='https://github.com/Thor2709/Cars-Racing.git'
BRANCH='refs/heads/downloads-13a'

def git(*args,data=None):
    return subprocess.check_output(['git','-C',str(ROOT),'-c','pack.threads=1',
               '-c','pack.window=0','-c','pack.compression=1','-c','core.compression=1',
               '-c','http.postBuffer=134217728',*args],input=data).decode().strip()

def store(blob):
    return git('hash-object','-w','--stdin',data=blob)

def tree(files):
    direct={}
    for name,oid in files.items():
        k,sep,more=name.partition('/')
        if sep:direct.setdefault(k,{})[more]=oid
        else:direct[k]=oid
    lines=[]
    for name,oid in sorted(direct.items()):
        if isinstance(oid,dict):row='040000 tree '+tree(oid)
        else:row='100644 blob '+oid
        lines.append((row+'\t'+name+'\0').encode())
    return git('mktree','-z',data=b''.join(lines))

def checkpoint(files,base,message):
    return git('commit-tree',tree(files),'-p',base,'-m',message)

def remote(ref):
    txt=git('ls-remote','origin',ref)
    return txt.split()[0] if txt else None

def archives(dest,stage,base):
    # The ordinary masters already exist on the source branch. Refer to them
    # through their object IDs so they need no second transfer.
    parent=git('rev-parse',base+'^{commit}')
    sets={}
    changes=[]
    summary={}
    for kind,name in [('Offline','offline'),('4K','masters'),('Site','site')]:
        path=dest/('Apex-Run-13A-'+kind+'.zip')
        files={}
        sizes={}
        summary[name]={}
        with zipfile.ZipFile(path) as z:
            for item in z.infolist():
                key=item.filename
                if name=='offline':key=key.removeprefix('Apex-Run-13A/')
                assert not key.startswith('/') and not item.is_dir()
                assert all(p and p!='..' and not p.startswith('.') for p in key.split('/'))
                assert key not in files and item.file_size<99_000_000
                b=z.read(item)
                sizes[key]=len(b)
                files[key]=store(b)
                summary[name][key]=hashlib.sha256(b).hexdigest()
                if name=='masters' and key.endswith('.glb'):
                    folder='road' if Path(key).stem.isnumeric() else 'cars'
                    assert files[key]==git('rev-parse',base+':apex/'+folder+'/output/'+Path(key).name)
                    sizes[key]=0
        if name=='site':assert 'index.html' in files and len(files)==101
        if name=='offline':assert set(files)=={'Read me.txt','play.html','vehicles.js'}
        if name=='masters':assert len(files)==18
        sets[name]=files.copy()
        partial={}
        size=0
        for key in sorted(files):
            if size and size+sizes[key]>62_000_000:
                parent=checkpoint(partial,parent,'Stage verified 13 A '+name+' files')
                changes.append([parent,None])
                size=0
            partial[key]=files[key]
            size+=sizes[key]
        parent=checkpoint(files,parent,'Package Apex Run 13 A '+name+' download')
        changes.append([parent,'refs/tags/13a-'+name])
    combined={'ThreeJS/'+k:v for k,v in sets['offline'].items()}
    combined.update(sets['masters'])
    combined.update({'Hosted/'+k:v for k,v in sets['site'].items()})
    combined['START-HERE.txt']=store(b'Apex Run 13 A\r\n\r\nExtract everything. Open ThreeJS/play.html to play. Keep vehicles.js beside it.\r\nIn the garage choose Load 4K to select the optional GLBs from Masters.\r\nHosted contains the static web build. Only the web build has a date limit.\r\n')
    last=checkpoint(combined,parent,'Collect the tested 13 A web, offline and optional inspection files')
    changes.append([last,None])
    (stage/'trees.json').write_text(json.dumps(changes,indent=1)+'\n')
    (stage/'downloads.json').write_text(json.dumps(summary,indent=1)+'\n')
    return changes

def publish(steps):
    assert git('remote','get-url','origin')==REPO
    current=remote(BRANCH)
    ids=[row[0] for row in steps]
    if current and current not in ids:raise RuntimeError('Unrelated remote history on '+BRANCH)
    pos=ids.index(current) if current else -1
    for i,(oid,tag) in enumerate(steps):
        if i>pos:
            git('push','origin',oid+':'+BRANCH)
            assert remote(BRANCH)==oid
        if tag:
            prior=remote(tag)
            if prior and prior!=oid:raise RuntimeError('Existing tag '+tag)
            if not prior:git('push','origin',oid+':'+tag)
            assert remote(tag)==oid
        print('Verified',i+1,'of',len(steps),oid,tag or BRANCH,flush=True)

if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('downloads',type=Path)
    ap.add_argument('stage',type=Path)
    ap.add_argument('base')
    ap.add_argument('--push',action='store_true')
    args=ap.parse_args()
    args.stage.mkdir(exist_ok=True,parents=True)
    plan=args.stage/'trees.json'
    steps=json.loads(plan.read_text()) if plan.exists() else archives(args.downloads,args.stage,args.base)
    print(len(steps),'prepared commits',flush=True)
    if args.push:publish(steps)
