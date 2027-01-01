"""Recheck the exported WebAssembly deck against actual lidar returns.
From track run python ../tests/turn_nine06.py [path/to/Fpoints.npy].
"""
import numpy as np
import sys,subprocess
from pathlib import Path
sys.path.insert(0,str(Path.cwd()))
import shoulder06 as sh
sh.pts=Path(sys.argv[1]) if len(sys.argv)>1 else sh.default.parent/'Fpoints.npy'
chunks=[]
for sign,lo,hi in sh.zones:
 t,d,m,y=sh.section(sign,lo-8,hi+8)
 idx=(t>=lo)&(t<hi)&(m>.085)&(m<2.18)
 chunks.append(np.c_[t,d,sh.height(t,d)+y][idx])
obs=np.vstack(chunks).astype('<f8')
subprocess.run(['node','../tests/turn_nine06.cjs','--observations','--save'],check=True,input=obs.tobytes())
