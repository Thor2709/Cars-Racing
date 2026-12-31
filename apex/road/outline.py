"""Project the inspected geometry and retain a vector copy of its outline."""
from match import *
def make(i,stage,sub):
 m=json.loads((root/'matches'/f'{i}.json').read_text())
 obs=observations[i-8]; w,h=m['image'];size=(round(800*h/w),800)
 camera=m['sampleCamera']
 shapes={'photo':obs['perimeter']}
 for label,source in [('Current',stage),('Original','first')]:
  figure=texture(Shape(i,source),camera,size,2)
  lines=cv2.findContours(figure,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)[0]
  line=cv2.approxPolyDP(max(lines,key=cv2.contourArea),1.77,True)
  shapes[label]=(line.reshape(-1,2)/2).tolist()
 d=root.parent/'media'/'road'/sub
 d.mkdir(exist_ok=True,parents=True)
 fm={'alignment':m,'contours':shapes,'dimensions':metrics(i,stage)}
 (d/f'{i:02d}.json').write_text(json.dumps(fm,indent=1)+'\n')
if __name__=='__main__':
 for j in sys.argv[3:] or range(8,15):make(int(j),sys.argv[1],sys.argv[2])

