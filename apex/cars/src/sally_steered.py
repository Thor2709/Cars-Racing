"""Same-source steering poses. Run from cars as for sally_render.py."""
from sally_render import *
def render(label):
 views=observation()
 table=read('../docs/SallyTurn.json')
 os.environ['WING']='0'
 for base,keys in [('studio',['station','discbrake','rosette','stud','marker']),('hero',['hero','forged'])]:
  os.environ['SALLY_TURN']=json.dumps(table[base]['rack'])
  model,res,_=load(5,True)
  for key in keys:
   draw(model,views[key]['camera'],True).save(output/(label+'-turn'+key+'.jpg'),quality=95,subsampling=0)
   print(label,key,flush=True)
  for r in res:r.release()
  del model,res
 review={**views,**{'turn'+k:q for k,q in views.items()if k in ('station','discbrake','rosette','stud','marker','hero','forged')}}
 (output/'views.json').write_text(json.dumps(review,indent=1)+'\n')
if __name__=='__main__':render(sys.argv[1])
