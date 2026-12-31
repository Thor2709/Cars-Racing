from form import *
from sculpt import sculpt
from importlib import import_module
def create(i,hi):
 b=Build(i,hi,sculpt(i,4096 if hi else 1024))
 for name,c,r,m in [('Platinum','d9dee4',.19,.94),('Chrome','c1ccdc',.104,.98),('Gunmetal','595e6e',.27,.82),('Alloy','a5adb7',.32,.94),('Carbon','151623',.48,.28),('Void','05060b',.68,.02),('Seal','1c1d24',.7,.01),('Diaphragm','272a38',.38,.18),('Red acrylic','9f0712',.19,.26),('Gold','e08b38',.27,.72),('Porcelain','eef3fd',.23,.32),('Violet','7136ac',.19,.61),('Ink','19101b',.56,.01)]:b.spec(name,c,r,m)
 for name,c,emit,power in [('Projector','ebf7ff','c8edff',5),('Halo','71a2fc','77b8ff',2),('Dipped','fff5cd','ffdf8f',4),('Diode','ffc02c','ff980f',2),('Brake','f33615','ff2007',2.4),('Stop','d0160c','ff0b06',1.36),('Beacon','ff982d','ff6700',1.35),('Violet LED','b349ff','b004ff',2.25),('Magenta','d935fe','e303ff',2.3),('Cyan','48edff','0cf6ff',2.9),('Mint','50ffad','00ff83',2.9),('Laser','53ff5b','00ff15',2.6),('Blue LED','2677ff','0349ff',2.5),('EQ peak','ffcc22','ffc900',2.1),('EQ limit','f42013','ff2a00',2.4),('EQ level','15d809','02ee0b',2.4)]:b.spec(name,c,.16,.37,emit,power)
 for stage in ['face','wheels',['boost','dj','wingo','snot','lightning','sally','doc','king'][i],'labels','running']:
  if Path('src/'+stage+'.py').exists():import_module(stage).setup(b)
 return b

