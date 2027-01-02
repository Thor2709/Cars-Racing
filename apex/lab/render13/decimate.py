"""Headless Blender 5.3.1 comparison. Use a separate Python 3.13 venv.

    python decimate.py data 8
    blender -b --factory-startup --python-exit-code 1 -P decimate.py -- data 8

No exported GLB is modified. The Blender alternative may move vertices.
Carry normals as attributes so the measurements include shading drift.
"""
import sys
import json
from pathlib import Path
import numpy as np
import bpy


def install(mesh,name,vectors):
    layer=mesh.attributes.new(name,'FLOAT_VECTOR','POINT')
    layer.data.foreach_set('vector',np.ascontiguousarray(vectors,dtype='f').ravel())


def build(root,slot):
    def path(key):return root/f'{slot}-{key}.bin'
    data=json.loads((root/f'{slot}.json').read_text())
    v=np.fromfile(path('pos'),'<f4').reshape(-1,3)
    n=np.fromfile(path('norm'),'<f4').reshape(-1,3)
    uv=np.fromfile(path('uv'),'<f4').reshape(-1,2)
    f=np.fromfile(path('full'),'<u4').reshape(-1,3)
    mesh=bpy.data.meshes.new('Painted shell')
    mesh.from_pydata(v.tolist(),[],f.tolist(),shade_flat=False)
    mesh.update()
    assert len(mesh.polygons)==len(f)
    install(mesh,'source_normal',n)
    install(mesh,'source_uv',np.c_[uv,np.zeros(len(v))])
    car=bpy.data.objects.new('Shell',mesh)
    bpy.context.scene.collection.objects.link(car)
    # Weight curved and open edges. Use bins to keep Blender calls bounded.
    edges=np.sort(np.concatenate([f[:,[0,1]],f[:,[1,2]],f[:,[2,0]]]),axis=1)
    lines,freq=np.unique(edges,axis=0,return_counts=True)
    a,b=lines.T
    cost=np.clip(np.sum((n[a]-n[b])**2,axis=1)*1.6,0.,1.)
    cost[freq!=2]=np.maximum(cost[freq!=2],.68)
    feature=np.zeros(len(v))
    for i in (a,b):np.maximum.at(feature,i,cost)
    group=car.vertex_groups.new(name='Reduction priority')
    for i in range(11):
        ix=np.flatnonzero(np.rint(10*feature)==i)
        if len(ix):group.add(ix.tolist(),1.-.095*i,'REPLACE')
    mod=car.modifiers.new('Equal budget','DECIMATE')
    mod.decimate_type='COLLAPSE'
    mod.use_collapse_triangulate=True
    results={}
    for tag in ['blender','weighted']:
        mod.vertex_group=group.name if tag=='weighted' else ''
        mod.vertex_group_factor=.5
        for tier,want in enumerate(data['counts'][1:],1):
            key=tag+str(tier)
            mod.ratio=want/len(f)
            bpy.context.view_layer.update()
            evaluated=car.evaluated_get(bpy.context.evaluated_depsgraph_get())
            reduced=evaluated.to_mesh(preserve_all_data_layers=True,depsgraph=bpy.context.evaluated_depsgraph_get())
            pts=np.empty((len(reduced.vertices),3),'<f')
            reduced.vertices.foreach_get('co',pts.ravel())
            tri=np.empty((len(reduced.loop_triangles),3),'<i')
            reduced.loop_triangles.foreach_get('vertices',tri.ravel())
            assert len(tri)>0 and tri.min()>=0 and tri.max()<len(pts)
            pts.tofile(path(key+'-pos'))
            tri.tofile(path(key))
            for name in ('normal','uv'):
                attr=np.empty_like(pts)
                reduced.attributes['source_'+name].data.foreach_get('vector',attr.ravel())
                if name=='uv':attr=attr[:,:2]
                else:
                    attr/=np.maximum(np.linalg.norm(attr,axis=1,keepdims=True),1e-8)
                assert np.isfinite(attr).all()
                attr.tofile(path(key+'-'+('uv' if name=='uv' else 'norm')))
            results[key]=dict(wanted=want,actual=len(tri),points=len(pts),ratio=mod.ratio)
            print(slot,key,results[key],flush=True)
            evaluated.to_mesh_clear()
    (root/f'{slot}-blender.json').write_text(json.dumps(dict(
        blender=bpy.app.version_string,build=bpy.app.build_hash.decode(),meshes=results),indent=2)+'\n')
    bpy.data.objects.remove(car,do_unlink=True)
    bpy.data.meshes.remove(mesh)


if __name__=='__main__':
    args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else sys.argv[1:]
    print('Decimate',bpy.app.version_string,bpy.app.build_hash,flush=True)
    bpy.context.scene.render.threads_mode='FIXED'
    bpy.context.scene.render.threads=1
    for slot in args[1:]:build(Path(args[0]),int(slot))
