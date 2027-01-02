"""Identify visible changes by surface pair for a view from compare_fleet."""
import sys
from collections import Counter
from compare_fleet import *
from trace import raster,shader

def compare(src,stage,slot,name):
    report=json.loads((stage/'visual'/'fleet.json').read_text())
    w=report['width']
    h=round(w*.54)
    cam=next(x for x in report['scores'] if x['id']==slot)['views'][name]['cam']
    views=[]
    for folder in [src,stage/'models']:
        m=list(glb(folder/f'{slot}.glb'))
        z,g,p=raster(m,cam,[0,0,w,h],1)
        views.append((g,z[:,:,1].astype(int),shader(z,p,-24)))
    (groups,a,x),(groups2,b,y)=views
    if groups!=groups2:raise ValueError('Part order changed')
    delta=np.max(np.abs(x.astype('i2')-y),axis=-1)
    for cutoff in [32,140]:
        change=delta>=cutoff
        print('limit',cutoff,np.count_nonzero(change))
        for (i,j),n in Counter(zip(a[change],b[change])).most_common(8):
            print(groups[i],groups[j],n)
    error=cv2.applyColorMap(np.clip(delta*3,0,255).astype('u1'),cv2.COLORMAP_INFERNO)
    cv2.imwrite(str(stage/'visual'/f'diff-{slot}-{name}.png'),np.vstack([x,y,error]))


if __name__=='__main__':compare(Path(sys.argv[1]),Path(sys.argv[2]),int(sys.argv[3]),sys.argv[4])
