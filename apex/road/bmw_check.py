"""Store the geometry, weld and visibility tests of the G11 study.
Use after leaks.py revision06 bm06revB 14, from road/."""
from audit import root,metrics
from weatherstrip import inspect
from stitch import report
from closures import audit
import json,hashlib
def main():
 path=root/'revision06'/'14.glb'
 visual=json.loads((root.parent/'dev/road05/bm06revB/14/inspection.json').read_text())
 data=dict(mesh='road/revision06/14.glb',sha256=hashlib.sha256(path.read_bytes()).hexdigest(),dimensions=metrics(14,'revision06'),
    seals=inspect(14,'revision06'),rails=report(14,'revision06'),joins=audit(14,'revision06'),opaqueGlass=visual)
 (root.parent/'docs/BMWMesh.json').write_text(json.dumps(data,indent=1)+'\n')
 print(path,data['sha256'],visual['total'])
if __name__=='__main__':main()
