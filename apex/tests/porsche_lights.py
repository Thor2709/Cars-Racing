from pathlib import Path
import sys,subprocess,os,hashlib,json
root=Path(__file__).resolve().parent.parent
slot=int(sys.argv[1]);assert 8<=slot<=14
base=root/'dev/road06'/('lamp'+str(slot))
for var,stage in [('race','models'),('master','output')]:
 folder=base/var;folder.mkdir(exist_ok=True,parents=True)
 for i in range(8,15):
  p=root/'road/revision06'/(str(i)+'-'+var+'.glb')
  if not p.is_file():p=root/'road'/stage/f'{i}.glb'
  dst=folder/f'{i}.glb'
  if not dst.exists()or not p.samefile(dst):
   tmp=folder/(str(i)+'.stage');os.link(p,tmp);os.replace(tmp,dst)
 result=folder/'summary.json'
 subprocess.run(['node','tests/lamps.cjs',str(folder),str(result)],cwd=root,check=True)
 data=json.loads(result.read_text())
 item=data['perVehicle'][slot-8]
 out={'states':data['states'],'part':var,'checks':data['checks'],'model':item,
  'sha256':hashlib.sha256((folder/f'{slot}.glb').read_bytes()).hexdigest()}
 (base/(var+'.json')).write_text(json.dumps(out,indent=1)+'\n')
