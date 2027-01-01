"""Camera registration for the Holden wagon. Measurements are image pixels
on the stated review grids, never paint samples. Freeze the original control
cage for every iteration. The sources are described in the two catalogs.
"""
import json,numpy as np
from pathlib import Path
from scipy.optimize import least_squares
from match import project
base=Path(__file__).resolve().parents[1]
def cameras():
 # Axle centres, active lamp axes and body features of the first mesh.
 # Each new revision is judged with these cameras held constant.
 cage=dict(FH=[879,339,890],RH=[3794,338,890],FA=[879,730,943],RA=[3794,726,943],FB=[879,4,799],RB=[3794,4,798],
  A=[1532,934,843],B=[2596,968,844],C=[3566,1001,839],D=[4301,1022,803],
  BT=[2678,1373,701],CT=[3441,1378,726],Dtop=[4100,1272,767],
  F=[39,637,0],R=[4857,959,0],FP=[-6,342,0],RP=[4867,767,0],
  FPL=[-6,342,186],FPR=[-6,342,-186],RPL=[4856,767,186],RPR=[4856,767,-186],
  F1=[1377,609,917],F2=[1458,344,905],F3=[1344,666,919],F4=[1417,509,914],
  FD=[2427,859,946],RD=[3407,912,946],M=[1797,1015,987],S=[3140,408,914],cap=[4051,869,914],
  Ft=[156,666,696],Dic=[101,310,714],FLin=[70,566,442],FLout=[257,798,790],
  Rt=[4820,837,670],RLin=[4796,981,555],RLout=[4480,724,891],wiper=[4777,1097,0],
  mid=[2140,1372,0],scuttle=[1366,957,0],screen=[1389,955,789],wing=[4601,1394,0],
  Rlamp=[4702,845,737],boot=[4885,544,0],nose=[6,417,0],rear=[4937,464,0])
 # sign resolves the nominal side of the photo. Prefix '_' flips a point
 # to the far side. Additional glass and lamp contours do not enter this fit.
 observations=[
 (1,'reviewVF-001',800,451,1,49.,4.4,dict(FH=[331,339],RH=[51,243],FA=[321,223],RA=[48,174],RB=[58,296],F=[685,221],FP=[704,313],FPL=[671,319],FPR=[738,304],F1=[244,239],F2=[240,297],FD=[131,159],RD=[63,140],M=[179,135],Ft=[474,237],Dic=[523,352],)),
 (3,'reviewVF-003',800,451,1,141.,4.55,dict(FH=[765,245],RH=[526,340],FA=[765,192],RA=[519,244],FB=[760,301],R=[110,148],RP=[118,207],RPL=[151,214],RPR=[85,205],S=[606,280],RD=[571,166],FD=[672,178],cap=[485,184],M=[730,146],Rlamp=[333,188])),
 (10,'ssvauto-001',1000,667,1,0.,11.,dict(F=[498,396],FP=[495,493],FPL=[435,493],FPR=[555,493],M=[250,266],_M=[746,266],FH=[230,472],_FH=[767,472],FB=[259,576],_FB=[735,576],Ft=[287,384],_Ft=[708,384],scuttle=[495,273],screen=[290,270],_screen=[694,270])),
 (19,'vfstrip-009',900,600,1,89.,26.,dict(FH=[735,360],RH=[321,360],F1=[663,324],F2=[650,359],FD=[509,290],RD=[365,283],cap=[284,287],S=[406,348],M=[602,271],A=[637,281],B=[470,273],C=[330,266],D=[244,262],BT=[467,214],CT=[347,217],Dtop=[270,231])),
 (11,'vfstrip-001',900,600,1,136.,5.7,dict(FH=[771,359],RH=[483,439],R=[170,318],RP=[174,362],wiper=[187,285],cap=[445,338],FD=[642,306],RD=[526,314],S=[567,402],F1=[735,333],M=[704,272],Rt=[312,351],C=[482,295],B=[609,285],BT=[571,210],CT=[466,222])),
 (20,'vfstrip-010',900,600,1,51.,6.1,dict(FH=[533,417],RH=[115,331],F=[799,336],FP=[813,409],Ft=[671,349],FD=[272,265],RD=[150,239],F1=[444,342],F2=[430,390],M=[373,248],cap=[88,237],B=[257,237],C=[132,215],BT=[272,157],CT=[172,156],Dic=[717,429])),
 (26,'vfmy-026',900,398,1,56.,8.5,dict(FH=[465,297],RH=[97,251],FB=[470,372],RB=[95,313],F=[752,214],FP=[766,285],F1=[385,218],F2=[377,273],FD=[244,151],RD=[135,133],M=[327,128],cap=[79,136],B=[241,125],C=[122,111],BT=[261,42],CT=[167,47],Dic=[621,296],Ft=[584,215])),
 (77,'vfsv-077',900,464,-1,-140.,10.,dict(FH=[74,333],RH=[418,359],FB=[76,397],RB=[419,437],R=[740,182],RP=[743,233],FD=[241,223],RD=[370,211],M=[159,190],F1=[116,274],F2=[131,327],Rt=[580,216],C=[417,183],B=[279,195],BT=[322,98],CT=[428,99])),
 (87,'VFbody-087',800,431,-1,-49.,6.8,dict(FH=[420,329],RH=[748,223],FB=[416,418],RB=[742,289],F=[95,240],FP=[79,321],F1=[502,234],F2=[511,288],FD=[636,145],RD=[728,119],M=[564,130],Ft=[281,247],A=[512,152],B=[640,120],C=[727,94],BT=[617,32],CT=[689,35])),
 (89,'VFbody-089',800,437,-1,-143.,6.,dict(FH=[36,225],RH=[321,327],FB=[39,282],RB=[328,414],R=[690,166],RP=[689,218],F1=[62,188],F2=[78,235],FD=[157,159],RD=[273,163],M=[97,123],Rt=[512,197],C=[320,141],B=[190,134],BT=[235,47],CT=[335,57],))]
 return cage,observations
def solve(cage,row):
 k,name,w,h,sign,yaw,D,obs=row
 xyz=np.array([np.array(cage[n.lstrip('_')])*[1.,1.,-sign if n.startswith('_')else sign]for n in obs])
 p=(xyz-[2336.5,0.,0.])[:,::-1]*[-.001,.001,-.001]
 t=np.array(list(obs.values()))
 cg=np.array([w*.5,h*.5])
 weights=np.array([3.85 if n in ('RH','FH') else 2.1 if n in ('F','R')else 1.5 if n in ('RP','FP','F1','F2','FD','RD','cap')else .67 for n in obs])
 if k==10:weights=np.array([1. if n.lstrip('_')not in ('FH','FB')else .03 for n in obs])
 def delta(v):return project(p,[*v,*cg])-t
 def errors(v):
  return np.r_[(delta(v)*weights[:,None]).ravel(),v[2]*.71,(v[0]-yaw)*(1.41 if k==19 else .141),(.5 if D<8. else .11)*(v[3]-D)]
 fit=least_squares(errors,[yaw,5.,0.,D,120. if k!=10 else 268.,*cg],bounds=([yaw-26,-14.,-8.,18. if k==19 else 3.11,72.,-80,-50],[yaw+26,9. if k==19 else 28.,8.,125.,386.,1.1*w,1.15*h]),loss='soft_l1',f_scale=5.4)
 x=fit.x
 error=delta(x)
 miss=np.linalg.norm(error,axis=1);m=np.argmax(miss)
 print(k,np.round(x,2),round(np.median(miss),2),round(miss[m],2),list(obs)[m],np.round(error[m],2))
 return dict(photo=name+'.jpg',size=[w,h],lens=[*x,*cg],medianPx=round(float(np.median(miss)),3),residualPx={n:np.round(a,3).tolist()for n,a in zip(obs,error)})
if __name__=='__main__':
 import sys
 p=base/'docs'/'VFCameras.json'
 cage,data=cameras()
 views={row[0]:solve(cage,row)for row in data}
 details={'lamp':(10,693,380,148),'nose':(10,499,445,492),'grille':(10,498,395,277),
 'wheel':(1,332,336,294),'side':(19,418,252,472),'driving':(1,242,226,268),
 'quarter':(3,527,144,306),'tail':(3,330,185,189),'back':(3,159,185,292),
 'handle':(11,520,308,229),'tips':(3,180,358,363),'rear':(11,214,333,422),
 'wing':(11,256,254,301),'optic':(1,493,227,232),'sill':(19,524,352,422),
 'vents':(10,496,309,473),'plate':(10,490,492,333),'arch':(20,526,376,364)}
 if '--write'in sys.argv:
  p.write_text(json.dumps(dict(scope='Fit against a fixed datum cage in the original coordinate system. The two original views set identity. Other views compare only the named related parts. Coordinates are image pixels. See vf_camera.py for observations and fitting.',views=views,details=details),indent=1)+'\n')
