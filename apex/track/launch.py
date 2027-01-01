"""Compile and verify an independent lossless overlay for the main straight."""
import cv2,subprocess,tempfile,pathlib,numpy as np
def make():
 root=pathlib.Path(__file__).resolve().parent.parent
 path=root/'build/env/launch.webp'
 with tempfile.TemporaryDirectory()as d:
  exe=str(pathlib.Path(d)/'sweep')
  cmd=['rustc','--edition=2021','-O',str(root/'track/launch.rs'),'-o',exe]
  subprocess.run(cmd+['--test'],check=True)
  subprocess.run([exe],check=True)
  subprocess.run(cmd,check=True)
  scan=np.frombuffer(subprocess.check_output([exe]),np.uint8).reshape((2048,3072))
 for i in range(7):
  assert np.array_equal(scan[256*i:256*(i+1),-32:],scan[256*(i+1):256*(i+2),:32])
 _,data=cv2.imencode('.webp',scan,[cv2.IMWRITE_WEBP_QUALITY,101])
 assert np.array_equal(cv2.imdecode(data,0),scan)
 tmp=path.with_suffix('.pending')
 tmp.write_bytes(data.tobytes())
 tmp.replace(path)
 print('Launch strip',len(data),'bytes',np.round(np.percentile(scan,[50,75,90,95,99,100]),2))
if __name__=='__main__':make()
