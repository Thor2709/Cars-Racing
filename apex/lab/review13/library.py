"""Reconcile the two historical reference catalogues with surviving markings.

From apex, compile the road study reader first
    cc -O3 -fPIC -shared cars/src/scan.c -lm -o cars/tmp/scan.so
    python lab/review13/library.py /path/to/private/output [--files /path/to/cache]

Imports local numerical studies. No remote content is fetched. No supplied or
catalogued photographs are bundled. Only a SHA-256 match establishes identity.
"""
from pathlib import Path
from collections import Counter
import ast
import base64
import argparse
import csv
import hashlib
import importlib
import json
import re
import sys

HERE=Path(__file__).resolve().parent
HOME=HERE.parents[1]
ROAD=HOME/'road'
sys.path.insert(0,str(ROAD))
DOC=HOME/'docs'
NAMES=('944 Turbo S','911 Turbo S 930','DB5','V8 Vantage 1977','V8 Vantage 2005',
       'Vantage 2025','730d xDrive M Sport','V70 R P2','Commodore VF SS V Redline Sportwagon')


def read(p):
    return json.loads(Path(p).read_text())


def indexed():
    src=read(DOC/'RoadReference06.json')
    assert hashlib.sha256((DOC/'ReferenceLibrary.json').read_bytes()).hexdigest()==src['parent_sha256']
    records={}
    for file,rows in [('ReferenceLibrary',read(DOC/'ReferenceLibrary.json')['photos']),
                      ('RoadReference06',src['photos'])]:
        for q in rows:
            if q['subject'] not in NAMES:continue
            name=q['photo']
            assert name not in records and q['url'].startswith(('http://','https://'))
            meta=src['sources'].get(q['group'],{}) if file=='RoadReference06' else {}
            records[name]=dict(q,id=NAMES.index(q['subject'])+8,book=file,
                page=meta.get('page',''),views=[])
    # These are older acquisition lists. They can contain similar years,
    # different bodies, repeat crops and drawings. No saved file hash.
    prefixes=[
        'car944- car44- ref-w944- refa view-44 cabin-m944',
        'car930- car911- ref-w930 refb view-30 cabin-cd930',
        'cardb- carDB5- ref-wdb5 refc view-db ex10- press10-',
        'car77- carV8- ref-w77 refd view-77 cabin-w77',
        'car05- carVH- ref-w05 refe view-05 cabin-v05',
        'carCM- carcur- carPR- press13- ex13- cabin-am-current',
        'carbm- g11mf- g11mr- g12base- ref-wg11 view-b1'
    ]
    for file in sorted((HOME/'refs').glob('motor[0-9]*')):
        for raw in file.read_text().splitlines():
            if not raw.startswith('real/'):continue
            name,url=raw[5:].split(maxsplit=1)
            if not name.lower().endswith(('.jpg','.png','.webp','.avif','.jpeg')):continue
            slot=next((i for i,labels in enumerate(prefixes) if name.startswith(tuple(labels.split()))),None)
            if slot is None:continue
            if name in records:
                assert records[name]['url']==url
                continue
            assert url.startswith(('http://','https://'))
            records[name]=dict(photo=name,url=url,subject=NAMES[slot],id=slot+8,book=file.name,
                status='link only',view='Older source candidate',restriction='Check year, body and crop. No stored digest.',
                sha256='',bytes=None,width=None,height=None,page='',views=[])
    return records


class Archive:
    def __init__(self):
        self.records=indexed()
        self.missing=set()

    def link(self,photo,study,w,h=None):
        if photo not in self.records:
            self.missing.add(photo)
            return dict(lines=[],points=[],ellipses=[])
        p=self.records[photo]
        if not h:h=round(w*p['height']/p['width'])
        rec=dict(study=study,size=[w,h],lines=[],points=[],ellipses=[])
        p['views'].append(rec)
        return rec

    def contours(self):
        trim={q['slot']:q for q in read(ROAD/'trim-targets.json')}
        for file in sorted(ROAD.glob('*.json')):
            if not re.fullmatch(r'(?:observations|oblique|assessment|bm[a-u]|hm[a-j]|pg[a-i]|vt[a-n]|am06[a-d])',file.stem):continue
            for q in read(file):
                name=q['ref']
                legacy=None
                if file.stem=='observations':
                    legacy=read(ROAD/'matches'/(str(q['slot'])+'.json'))
                    assert legacy['ref']==name
                    wh=legacy['image']
                elif file.stem=='oblique':
                    legacy=next(v for v in read(ROAD/'oblique-lenses.json') if v['slot']==q['slot'])
                    wh=legacy['imageSize']
                if legacy and name in self.records:
                    self.records[name].update(width=wh[0],height=wh[1],view=q['credit'],status='historic study')
                frame=self.link(name,file.name,q['width'],q.get('height'))
                if legacy:frame['camera']=legacy['sampleCamera']
                frame['note']=q.get('remarks',q.get('notes',q.get('credit','')))
                for tag in ('perimeter','screen'):
                    if q.get(tag):frame['lines'].append([tag,q[tag]])
                for path in q.get('glass',[]):
                    frame['lines'].append(['glass',path])
                for tag in ('hubs','signals','trim'):
                    for p in q.get(tag,[]):
                        frame['points'].append([tag,*p[:2]])
                for tag,boxes in q.get('apertures',{}).items():
                    for a,b,c,d in boxes:
                        frame['lines'].append([tag+' bounds',[[a,b],[c,b],[c,d],[a,d],[a,b]]])
                if file.stem in ('observations','oblique'):
                    values=trim[q['slot']]['primary'if file.stem=='observations' else 'oblique']
                    for tag,p in values.items():frame['points'].append([tag,*p])
                lens=ROAD/(file.stem+'-lenses.json')
                if lens.is_file():
                    deck=read(lens)
                    obs=deck.get(str(q['slot']),{}) if isinstance(deck,dict) else next((q0 for q0 in deck if q0.get('ref')==name),{})
                    if obs.get('ref')==name:frame['camera']=obs.get('camera')

    def stations(self):
        # Import the original markings, never point positions projected
        # from the subsequently fitted cars.
        for name,prefix in [('type951','Type951'),('type951_tail','Type951Tail'),
            ('type930','Type930'),('type930_front','Type930Front'),('db5','DB5'),
            ('v540','V540'),('vh43','VH43'),('am6','AM6')]:
            module=importlib.import_module(name+'_view')
            views=read(DOC/(prefix+'Cameras.json'))['views']
            rows={**getattr(module,'measure',{}),**getattr(module,'rear',{})}
            if name=='type930':
                src=ast.parse((ROAD/'type930_view.py').read_text())
                cases=next(q.value for q in ast.walk(src) if isinstance(q,ast.Assign)
                           and any(getattr(t,'id',None)=='cases' for t in q.targets))
                rows.update(ast.literal_eval(cases))
                for k,(key,_,contacts,y,roof,_,(a,b,c,d)) in module.scenes.items():
                    rows[k]=(key,dict(roof=roof,tyre1=[contacts[0],y],tyre2=[contacts[1],y],
                                         plateTL=[a,b],plateBR=[c,d]))
            for key,v in views.items():
                photo=v['photo']
                row=next((q for q in rows.values() if q[0]+'.jpg'==photo),None)
                if not row:continue
                frame=self.link(photo,name+'_view.py · '+key,*v['size'])
                frame['camera']=v['lens']
                frame['points'].extend([s,*xy]for s,xy in row[-1].items())

    def estates(self):
        import p2_edges,vf_edges,vf_camera
        from estate_view import projects,to_studio
        def parse(pts):
            return [[float(c)for c in p.split(',')]for p in pts.split()]
        p2=read(ROAD/'p2-photos.json')
        for q in p2['profiles']+p2['ends']:
            frame=self.link(q['photo'],'p2-photos.json',777,517)
            frame['lines'].append(['outline',parse(q['outline'])])
            for tag in ('glass','lamps','mirrors','seams','cutouts'):
                frame['lines'].extend([tag,parse(s)]for s in q.get(tag,[]))
            for label,xy in q.get('features',{}).items():frame['points'].append([label,*xy])
            for x,y,r in q.get('round',[]):frame['ellipses'].append(['ring',x,y,r,r,0])
            for tag,r in zip(('front','rear'),q.get('radii',[])):
                frame['ellipses'].append([tag,*q[tag],r,r,0])
        cameras=projects()
        edges=p2_edges.traces()
        for basename,code,w,h in [('p2-cameras','p2vc',777,517),('p2-cross','p2cross',1500,1000)]:
            active=None
            for raw in (ROAD/(basename+'.txt')).read_text().splitlines():
                tok=raw.split('#')[0].split()
                if not tok:continue
                if tok[0]=='@':
                    k=int(tok[1])
                    active=self.link(f'{code}-{k:03}.jpg',basename+'.txt',w,h)
                    active['camera']=to_studio(*cameras[k])
                    if code=='p2cross':
                        for tag,loops in edges.get(k,{}).items():
                            active['lines'].extend([tag,p.tolist()]for p in loops)
                elif active is not None:
                    active['points'].append([tok[0],float(tok[1]),float(tok[2])])
        for q in read(ROAD/'vf-photos.json')['views']:
            frame=self.link(q['photo'],'vf-photos.json',800,q['height'])
            for tag in ('shape','glazing','panels','trim'):
                frame['lines'].extend([tag,parse(p)]for p in q.get(tag,[]))
            for item in q.get('hubs',[]):frame['ellipses'].append(['wheel',*item])
            for label,xy in q.get('features',{}).items():frame['points'].append([label,*xy])
        cams=read(DOC/'VFCameras.json')['views']
        guides=vf_edges.guides()
        for k,name,w,h,*_,marks in vf_camera.cameras()[1]:
            f=self.link(name+'.jpg','vf_camera.py · '+str(k),w,h)
            f['camera']=cams[str(k)]['lens']
            f['points'].extend([s,*xy]for s,xy in marks.items())
            for label,paths in guides[k].items():
                f['lines'].extend([label,parse(p)]for p in paths)

    def collect(self):
        self.contours()
        self.stations()
        self.estates()
        for p in self.records.values():
            pts=paths=ovals=0
            terms=set()
            for v in p['views']:
                for label,path in v['lines']:
                    assert len(path)>1 and all(len(pt)==2 for pt in path),(p['photo'],label,path[:2])
                    pts+=len(path)
                    paths+=1
                    terms.add(label)
                for label,x,y in v['points']:
                    pts+=1
                    terms.add(label)
                for label,x,y,a,b,roll in v['ellipses']:
                    terms.add(label)
                    ovals+=1
            p.update(marks=pts,paths=paths,ovals=ovals,features=' '.join(sorted(terms)))
        return list(self.records.values())


def summary(rows):
    return dict(records=len(rows),catalogued=sum(bool(q['sha256']) for q in rows),
        distinctDigests=len({q['sha256']for q in rows if q['sha256']}),
        annotated=sum(bool(p['views'])for p in rows),
        views=sum(len(p['views']) for p in rows),
        marks=sum(p['marks']for p in rows),lines=sum(p['paths']for p in rows),
        ovals=sum(p['ovals']for p in rows),byStatus=Counter(q['status']for q in rows))


def identify(rows,folder):
    sizes={q['bytes'] for q in rows}
    ids={q['sha256'] for q in rows}
    seen={}
    for f in sorted(folder.rglob('*')):
        if f.is_symlink() or not f.is_file() or f.stat().st_size not in sizes:continue
        with f.open('rb') as s:key=hashlib.file_digest(s,'sha256').hexdigest()
        if key in ids:seen.setdefault(key,str(f.relative_to(folder)))
    return {r['photo']:seen[r['sha256']] for r in rows if r['sha256'] in seen}


def high_density(folder):
    """Embed only the local diagnostic crops, never collected publisher pages."""
    import cv2
    current=[]
    for key in ['view14','view16','view05']+['car'+str(i)for i in range(8,15)]:
        extra=folder/(key+'-features.json')
        if not extra.exists():continue
        frame=read(folder/(key+'.json'))
        if frame.get('manual'):continue
        other=read(extra)
        if any(other[k]!=frame[k] for k in ['photoHash','glbHash','cam']):raise ValueError('Rerun '+key)
        w,h=frame['size']
        parts=frame['parts']+other['parts']
        pts=sum(len(p['source'])for p in parts)
        hits=sum(sum(p['measured'])for p in parts)
        lines=[[p['name'],[[round(x,2),round(y,2)]for x,y in p['source']]]for p in parts]
        img=cv2.imread(str(folder/(key+'-source.png')))
        if w>1800:img=cv2.resize(img,(1800,round(h*1800/w)),interpolation=cv2.INTER_AREA)
        ok,raw=cv2.imencode('.webp',img,[cv2.IMWRITE_WEBP_QUALITY,94])
        if not ok:raise ValueError('Could not package '+key)
        desc=frame.get('view','Project reference').split('-',1)[-1]
        source=''
        credit=frame['credit']
        if key.startswith('car'):
            txt=(HOME/'show/real'/str(frame['car'])/'Readme.txt').read_text()
            source=next((line for line in txt.splitlines()if line.startswith('https://')),'')
            if frame['car']==14:credit+=' · cropped photograph with overlay · CC BY-SA 4.0 · https://creativecommons.org/licenses/by-sa/4.0/'
        study=dict(study='Pixel tracing',size=[w,h],lines=lines,points=[],ellipses=[],dense=True)
        current.append(dict(photo=('Photo '+frame['ref']+' · '+desc if key.startswith('view') else frame['ref']),
            subject=NAMES[frame['car']-8],id=frame['car'],view=desc,status='Current',width=w,height=h,
            marks=pts,paths=len(parts),hits=hits,features=' '.join(p['name']for p in parts),
            restriction=frame.get('note',''),book=credit,asset='data:image/webp;base64,'+base64.b64encode(raw).decode(),
            url=source,page='',sha256='',views=[study]))
    return current


def projection_bundle(folder,models=None):
    """Only include new game projections. The catalogue stays portable."""
    if folder is None:return {}
    rows=read(folder/'index.json')
    stamps={slot:hashlib.sha256((models/f'{slot}.glb').read_bytes()).hexdigest()
            for slot in {v['slot']for v in rows}} if models else None
    images={}
    for v in rows:
        if stamps and v['glbHash']!=stamps[v['slot']]:
            raise ValueError('A model changed. Rerun historical.py')
        name=v['model']
        if Path(name).name!=name:raise ValueError('Invalid projection name')
        if name not in images:
            images[name]='data:image/webp;base64,'+base64.b64encode((folder/name).read_bytes()).decode()
    return dict(views=rows,images=images)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('out',type=Path)
    p.add_argument('--files',type=Path)
    p.add_argument('--current',type=Path)
    p.add_argument('--projections',type=Path)
    p.add_argument('--models',type=Path)
    args=p.parse_args()
    out=args.out
    out.mkdir(exist_ok=True,parents=True)
    archive=Archive()
    data=archive.collect()
    report=dict(total=summary(data),cars={name:summary([q for q in data if q['subject']==name])for name in NAMES},
                unmatched=sorted(archive.missing))
    print(report['total'],report['unmatched'])
    (out/'archive-summary.json').write_text(json.dumps(report,indent=1)+'\n')
    payload=json.dumps(data,ensure_ascii=False,allow_nan=False,separators=(',',':'))
    (out/'photo-library.json').write_text(payload+'\n')
    if args.files:
        found=identify(data,args.files)
        print('Original files identified',len(found))
        (out/'local-matches.json').write_text(json.dumps(found,indent=1)+'\n')
    fields='id subject photo view status width height marks paths ovals features restriction url page sha256 bytes book'.split()
    with (out/'photo-library.csv').open('w',encoding='utf-8-sig',newline='') as handle:
        wr=csv.DictWriter(handle,fields,extrasaction='ignore')
        wr.writeheader()
        for row in sorted(data,key=lambda r:(r['id'],-r['marks'],r['photo'])):
            wr.writerow({k:"'"+v if isinstance(v,str)and v.startswith(('=','+','-','@'))else v for k,v in row.items()})
    page=HERE/'library.html'
    if page.is_file():
        src=page.read_text().replace('type="application/json">[]',
            'type="application/json">'+payload.replace('<','\\u003c'),1)
        if args.current:
            latest=json.dumps(high_density(args.current),separators=(',',':'))
            src=src.replace('type="application/json">[]','type="application/json">'+latest.replace('<','\\u003c'),1)
        projections=json.dumps(projection_bundle(args.projections,args.models),separators=(',',':'))
        src=src.replace('type="application/json">{}','type="application/json">'+projections.replace('<','\\u003c'),1)
        src=src.replace('/* Local edge measurements */',(HERE/'local_edges.js').read_text())
        (out/'photo-library.html').write_text(src)


if __name__=='__main__':main()
