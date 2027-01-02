"""Inspect the exact meshoptimizer index buffers used in game at distance.
Run read-levels.cjs first. Sizing is fixed between levels to expose changes.
"""
from compare_fleet import *
def render(stage,slot,views,width):
    name=stage/'models'/f'{slot}.glb'
    folder=stage/'buffers'/str(slot)
    assert folder.is_dir()
    b=name.read_bytes()
    doc=json.loads(b[20:20+int.from_bytes(b[12:16],'little')])
    mesh=list(glb(name))
    keys=[(node['mesh'],p) for node in doc['nodes'] for p in range(len(doc['meshes'][node['mesh']]['primitives']))]
    assert len(mesh)==len(keys)
    output=stage/'levels'
    output.mkdir(exist_ok=True)
    h=round(.54*width)
    for label,angle in views.items():
        cam=camera(mesh,angle,width,h)
        models=mesh.copy()
        frames=[]
        for k in range(3):
            if k:
                for i,(m,p) in enumerate(keys):
                    file=folder/f'{m}-{p}-{k}.bin'
                    if file.exists():
                        faces=np.fromfile(file,'<u4').reshape(-1,3)
                        models[i]=(*models[i][:-1],faces)
            picture=draw(models,cam,width,h)
            if k==0:base=picture
            q=delta(base,picture)
            print(slot,label,k,sum(len(v[-1]) for v in models),round(q['rgbMean'],4),round(q['silhouettePct'],4),flush=True)
            frames.append(picture[0])
        assert cv2.imwrite(str(output/f'{slot}-{label}.png'),np.vstack(frames))
if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('stage',type=Path)
    ap.add_argument('slots',nargs='+',type=int)
    ap.add_argument('--width',type=int,default=640)
    ap.add_argument('--rear',action='store_true')
    args=ap.parse_args()
    for slot in args.slots:
        render(args.stage,slot,{'rear':(180,3)} if args.rear else
               {'rear':(180,3),'front':(0,3),'side':(-90,2)},args.width)
