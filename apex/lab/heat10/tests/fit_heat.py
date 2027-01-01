import numpy as np,subprocess,sys
from scipy.optimize import least_squares
from io import StringIO
p=np.loadtxt('audit/points.csv',delimiter=',',skiprows=1)[:91]
ref=np.c_[(p[:,1]+p[:,2])/2,p[:,3],(p[:,4]+p[:,5])/2]
scale=[.065,15.,.65,.22,.06,2.1]
mid=[.31,56.,3.5,.72,.343,3.2]
def residual(x):
 a=subprocess.check_output(['./audit/tune','audit/points.csv','25','36','1.13','0.011',*map(str,x)],text=True)
 y=np.loadtxt(StringIO(a),delimiter=',',skiprows=1)[:,2:5]
 # Each five-second interval is one observation, with a 4 K scale.
 return np.r_[((y[5::5]-ref[5::5])/4.).ravel(),(x-mid)/scale]
for seed in [mid,[.435,62.,4.1,.9,.41,2.1]]:
 fit=least_squares(residual,seed,diff_step=.002,max_nfev=37,bounds=([.18,23.,1.9,.35,.28,.4],[.56,93.,5.6,1.36,.49,8.5]),ftol=3e-7)
 print(fit.x,round(fit.cost,4),fit.nfev,flush=True)
 print((4*residual(fit.x)[:-6]).reshape(-1,3)[::4],flush=True)
