"""Register hand traces from the left panels against uncompressed GLBs.
The z buffer sees glass as a solid for measuring apertures. The inspection
shader uses a pair of broad bands to reveal sheet metal curvature. It does
not attempt the production lighting, texture atlas or transparent passes.
"""
import argparse,ctypes,json,math
from pathlib import Path
import cv2
import native13
import numpy as np
from scipy.spatial import cKDTree

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
lib=ctypes.CDLL(str(HERE/'raster.so'))
ptr=ctypes.c_void_p
size=ctypes.c_size_t
lib.project.argtypes=[ptr,size,ptr,size,ptr,ctypes.c_uint32,size,size,ptr]
lib.project.restype=ctypes.c_bool
if hasattr(lib,'project_window'):
    lib.project_window.argtypes=lib.project.argtypes+[size,size]
    lib.project_window.restype=ctypes.c_bool
cv2.setNumThreads(1)

def glb(path, *, raised=False):
    blob=path.read_bytes()
    length=int.from_bytes(blob[12:16],'little')
    doc=json.loads(blob[20:20+length])
    def array(ix):
        a=doc['accessors'][ix]
        view=doc['bufferViews'][a['bufferView']]
        assert 'byteStride' not in view and view['buffer']==0
        n={'VEC3':3,'VEC4':4,'SCALAR':1}[a['type']]
        dtype={5121:'u1',5123:'<u2',5125:'<u4',5126:'<f4'}[a['componentType']]
        return np.frombuffer(blob,dtype,n*a['count'],28+length+view['byteOffset']+a.get('byteOffset',0)).reshape(-1,n)
    for node in doc['nodes']:
        assert not {'rotation','matrix','scale'} & node.keys()
        for prim in doc['meshes'][node['mesh']]['primitives']:
            a=prim['attributes']
            pos,n=array(a['POSITION']),array(a['NORMAL'])
            if not raised and node['name'] in ('PodL','PodR'):
                # Stored at full lift. Apply the daytime pose from build/rig.js.
                t=doc['nodes'][0]['extras']['rig'].get('podTravel')
                if not t:continue
                c,s=math.cos(t),math.sin(t)
                r=np.float32([[1,0,0],[0,c,-s],[0,s,c]])
                pos,n=pos@r,n@r
            pos=pos+np.float32(node['translation'])
            occ=array(a['COLOR_0'])[:,0:1]/255 if 'COLOR_0' in a else np.ones_like(n[:,:1])
            f=np.ascontiguousarray(array(prim['indices']).reshape(-1,3),'u4')
            m=doc['materials'][prim['material']]
            yield node['name'],m,pos,n,occ,f

from camera import view

def raster(mesh,cam,box,ss,window=None):
    rot=np.float32(view(cam)).T
    x0,y0,w,h=box
    d,k,x,y=cam[3:7]
    shift=np.zeros(2,'f')
    if len(cam)==9:
        shift[:]=[(x-cam[7])/k,(y-cam[8])/k]
        x,y=cam[7:9]
    par=np.float32([(x-x0)*ss,(y-y0)*ss,k*ss,1/d if d else 0])
    draw=lib.project
    extra=()
    if window is not None:
        left,top,tw,th=window
        if not (0<=left<left+tw<=w and 0<=top<top+th<=h):raise ValueError('Window outside view')
        if not hasattr(lib,'project_window'):raise RuntimeError('Rebuild raster.so')
        w,h=tw,th
        draw=lib.project_window
        extra=(left*ss,top*ss)
    frame=np.zeros((h*ss,w*ss,6),'f')
    frame[:,:,0]=-100.
    groups=[('','background')]
    mats=[[.018,.024,.036,.6,.0]]
    for node,m,pos,normal,occ,f in mesh:
        v=np.ascontiguousarray(np.hstack([(pos-np.float32([0,.65,0]))@rot,normal@rot,occ]),'f')
        if len(cam)==9:v[:,:2]+=shift
        if not draw(v.ctypes.data,len(v),f.ctypes.data,len(f),par.ctypes.data,len(groups),w*ss,h*ss,frame.ctypes.data,*extra):
            raise ValueError('Invalid camera or triangle')
        groups.append((node,m['name']))
        prop=m.get('pbrMetallicRoughness',{})
        mats.append([*prop.get('baseColorFactor',[1.,1.,1.,1.])[:3],
                     prop.get('roughnessFactor',1.),prop.get('metallicFactor',1.)])
    return frame,groups,np.float32(mats)

def shader(frame,mats,angle):
    if native13.NATIVE:return native13.shade(frame,mats,angle)
    ids=frame[:,:,1].astype('i')
    n=frame[:,:,2:5]
    n=n/np.maximum(.01,np.linalg.norm(n,axis=2,keepdims=True))
    x,y,z=n.transpose(2,0,1)
    a=np.deg2rad(angle)
    f=2*z*(y*math.cos(a)+x*math.sin(a))
    base=mats[ids]
    rough=base[:,:,3]
    metal=base[:,:,4]
    v=np.abs(z)
    diff=(.32+.69*np.maximum(.0,.65*v-.55*y-.4*x)+.32*np.maximum(-y,0))*frame[:,:,5]
    band=lambda mid,width:np.exp(-((f-mid)/(width+.32*rough))**2)
    reflection=band(-.55,.058)*1.2+band(.14,.019)*.62+band(-.95,.12)*.47+band(.74,.079)*.3
    amount=(.13+.78*metal+.82*(1.-v)**4)*(1.-.77*rough)
    rgb=base[:,:,:3]*(diff+.25*reflection)[:,:,None]+(amount*reflection)[:,:,None]
    rgb[ids==0]=mats[0,:3]
    return np.uint8(np.clip(np.sqrt(rgb)*255,0,255))[:,:,::-1].copy()

def select(groups,key):
    def keep(node,mat):
        if not node:return False
        if key=='outline':return node not in ('Mirrors','Aerial')
        if key=='wheel':return mat=='Tyre'
        if key=='pod':return node in ('PodL','PodR')
        if key=='full':return True
        if key=='glass':return mat in ('Glass','Privacy')
        if key=='mirror':return node=='Mirrors'
        if key=='paint':return mat=='Pearl base and lacquer'
        if key=='light':return mat in ('Headlamps','Red glass','Clear','Amber glass','Garnet cover','Rear guides','Projector glass','Dual','Brake','Tail and brake','Reverse','Daylight','Position','Amber','Projector lens','Full beam')
        return mat in key.split('|')
    return np.array([keep(*g) for g in groups])

def line(points):
    pts=np.float64(points).reshape(-1,2)
    dist=np.r_[0,np.cumsum(np.linalg.norm(np.diff(pts,axis=0),axis=1))]
    x=np.linspace(0,dist[-1],max(2,round(dist[-1]*2)))
    return np.array([np.interp(x,dist,c) for c in pts.T]).T

def component(mask,xy,ss):
    """Independent reverse distance for a closed, isolated boundary.

    Include holes for cut-outs through paint. Reject partial features,
    components clipped at a frame edge, distant and ambiguous matches.
    """
    if np.linalg.norm(xy[0]-xy[-1])>.01:
        return None
    curve=np.int32(np.round(xy*ss))
    area=cv2.contourArea(curve)
    if area<64:
        return None
    x,y,w,h=cv2.boundingRect(curve)
    mx,my=max(w//2,ss*12),max(h//2,ss*12)
    ox,oy=max(0,x-mx),max(0,y-my)
    roi=mask[oy:y+h+my,ox:x+w+mx]
    target=np.zeros_like(roi)
    cv2.fillPoly(target,[curve-np.int32([ox,oy])],1)
    # Close subpixel separators, retaining actual parts and slots.
    filled=cv2.morphologyEx(roi,cv2.MORPH_CLOSE,np.ones((ss//2*2+1,ss//2*2+1),'u1')) if ss>1 else roi
    found=[]
    for contour in cv2.findContours(filled,cv2.RETR_LIST,cv2.CHAIN_APPROX_NONE)[0]:
        if not .38*area<cv2.contourArea(contour)<2.0*area:continue
        l,t,a,b=cv2.boundingRect(contour)
        if l*t==0 or l+a==roi.shape[1] or t+b==roi.shape[0]:continue
        actual=np.zeros_like(roi)
        cv2.fillPoly(actual,[contour],1)
        iou=np.count_nonzero(target&actual)/np.count_nonzero(target|actual)
        if iou>.4:found.append((iou,contour[:,0,:]))
    if not found:return None
    found.sort(key=lambda val:-val[0])
    if len(found)>1 and found[1][0]>found[0][0]-.08:return None
    iou,contour=found[0]
    edge=(contour+[ox+.5,oy+.5])/ss
    other=line(np.concatenate([edge,edge[:1]]))
    fwd=cKDTree(other).query(xy)[0]
    rev=cKDTree(xy).query(other)[0]
    return [round(float(v),3) for v in (iou,fwd.mean(),rev.mean(),(fwd.mean()+rev.mean())*.5)]

def compare(mesh,spec,out,ss=2,angle=0,closed=None):
    box=spec['box']
    frame,groups,mats=raster(mesh,spec['cam'],box,ss)
    ids=native13.ids(frame,groups) if spec['trace'] else None
    img=shader(frame,mats,angle)
    w,h=box[2:]
    save=lambda suffix:cv2.imwrite(str(out)+suffix+'.png',cv2.resize(img,(w,h),interpolation=cv2.INTER_AREA))
    save('')
    data={}
    trees={}
    masks={}
    for name,(key,*points) in spec['trace'].items():
        if key not in trees:
            mask=native13.select(select(groups,key),ids)
            masks[key]=mask
            edge=mask-cv2.erode(mask,np.ones((3,3),'uint8'))
            if not edge.any():raise ValueError(f'No pixels for {key} in {out}')
            trees[key]=cKDTree((cv2.findNonZero(edge).reshape(-1,2)+.5)/ss)
        xy=line(points)-box[:2]
        if closed is not None:
            item=component(masks[key],xy,ss)
            if item is not None:closed[name]=item
        dist,idx=trees[key].query(xy)
        delta=trees[key].data[idx]-xy
        data[name]=[round(float(x),2) for x in (dist.mean(),np.quantile(dist,.95),*delta.mean(axis=0))]
        cv2.polylines(img,[np.int32(np.round(ss*xy))],False,(0,215,255),ss,cv2.LINE_AA)
        for point in np.float64(points).reshape(-1,2):
            cv2.circle(img,np.int32((point-box[:2])*ss),ss+1,(0,95,255),-1,cv2.LINE_AA)
    for points in spec.get("guides",{}).values():
        xy=line(points)-box[:2]
        cv2.polylines(img,[np.int32(np.round(ss*xy))],False,(251,216,53),ss,cv2.LINE_AA)
    if spec['trace']:save('-target')
    return data

def dump(specs,dest):
    rows=[]
    for name,value in specs.items():
        trace=',\n'.join('   '+json.dumps(k)+':'+json.dumps(v,separators=(',',':')) for k,v in value['trace'].items())
        h=json.dumps({k:v for k,v in value.items() if k!='trace'},separators=(',',':'))[:-1]
        rows.append(' '+json.dumps(name)+':'+h+',\n  "trace":{\n'+trace+'\n  }}')
    dest.write_text('{\n'+',\n'.join(rows)+'\n}\n')

def main():
    p=argparse.ArgumentParser()
    p.add_argument('folder',type=Path)
    p.add_argument('out',type=Path)
    p.add_argument('slots',nargs='*',type=int)
    p.add_argument('--angle',type=float,default=0)
    p.add_argument('--ss',type=int,default=2)
    a=p.parse_args()
    a.out.mkdir(exist_ok=True,parents=True)
    specs=json.loads((HERE/'panels.json').read_text())
    report={}
    for slot in a.slots or sorted({s['id'] for s in specs.values()}):
        mesh=list(glb(a.folder/f'{slot}.glb'))
        for key,s in specs.items():
            if slot!=s['id']:continue
            report[key]=compare(mesh,s,a.out/key,a.ss,a.angle)
            print(key,' '.join(f'{k}={v[0]}' for k,v in report[key].items()),flush=True)
        del mesh
    (a.out/'measures.json').write_text(json.dumps(report,indent=1)+'\n')
if __name__=='__main__':main()
