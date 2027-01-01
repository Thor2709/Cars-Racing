"""Test the quantised, road-course #43 with static and moving poses."""
from pathlib import Path as P
import json,tempfile,subprocess,sys
from sally_steering import APP,scan
def run():
    d=APP/'tests';b=APP/'build'
    poses=json.loads(subprocess.check_output(['node',str(d/'wheel_pose.cjs'),str(b),'7']))
    with tempfile.TemporaryDirectory()as t:
        car=P(t)/'king.glb'
        subprocess.run(['node',str(d/'read-mesh.cjs'),str(b/'packed/7.glb'),str(car)],check=True)
        result=scan(car,True,poses['poses'],7)
    for axle in result.values():
        assert axle['worst']['supportMarginMM']>0
        assert all(row['withOverlap']==0 for row in axle['poses'])
    P(sys.argv[1] if len(sys.argv)>1 else 'Steering08.json').write_text(json.dumps(dict(poses=poses,result=result),indent=1)+'\n')
if __name__=='__main__':run()
