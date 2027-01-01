"""Register the operator's Turn 9 aerial e013 and hillside view e012.
Run from track. The road lines and inside wall use the working scales
below. Only the second fit uses two approximate paint ties.
"""
from crest06 import errors,worldpose
import json
from camera_match import *
from safety import wall
def aim(t,x,y,t2,x2,f,roll=0.):
 c=around(t,x); c[1]=y
 d=around(t2,x2)-c
 return [*c,np.arctan2(d[2],-d[0]),np.arctan2(d[1],np.linalg.norm(d[::2])),roll,f]
def wallpts(t,sign,y=0.):
 xy=interp(t,wall(sign)[0])
 a,b=signed(xy).T
 return np.stack([a,height(t,sign*interp(t,road[:,5]))+y,b],-1)
def look(eye,trg,f,roll=0):
 s,t=signed(np.array(eye)[::2]);u,v=signed(np.array(trg)[::2]);dx=u-s;dz=v-t
 return [s,eye[1],t,np.arctan2(dz,-dx),np.arctan2(trg[1]-eye[1],np.hypot(dx,dz)),roll,f]
def aero(c):
 a=Camera(780,439,c)
 a.line('outer',edge(np.arange(1910,2490,.8),-1,-.07),[[458,79],[533,99],[595,121],[632,155],[655,193],[670,226],[671,260],[662,285],[634,313],[594,332],[540,346],[485,352],[403,352],[336,346],[283,336],[215,318],[154,296],[101,268],[67,245],[45,222],[34,197],[41,156],[39,132],[16,108],[1,102]])
 a.line('inner',edge(np.arange(1910,2490,.8),1,-.07),[[445,82],[499,101],[543,126],[571,158],[576,186],[572,208],[558,241],[529,267],[506,276],[462,285],[424,287],[373,284],[314,273],[260,256],[204,234],[174,224],[143,204],[129,179],[112,140],[95,121],[68,104],[45,95],[0,89]])
 a.line('centre fence',wallpts(np.arange(1995,2366,.6),1),[[513,110],[534,131],[547,155],[546,182],[530,215],[513,235],[471,256],[426,267],[372,267],[325,259],[264,243],[207,225],[179,199],[158,174],[147,132],[125,106]],.48)
 a.prior=lambda v:(v-a.c0)/np.array([21.,4.,19.,.091,.052,.007,73.])
 return a
def hillside(c):
 a=Camera(780,520,c)
 a.line('outer',edge(np.arange(2077,2325,.5),-1,-.07),[[5,249],[145,247],[372,249],[528,254],[600,263],[638,272],[661,287],[645,303],[566,334],[496,354],[384,379],[240,405],[49,432],[5,437]])
 a.line('inner',edge(np.arange(2077,2325,.5),1,-.07),[[331,272],[384,277],[427,286],[443,294],[429,303],[381,316],[327,329],[258,341],[141,360],[4,379]])
 a.line('inside wall',wallpts(np.arange(2120,2323,.6),1),[[233,278],[344,283],[374,292],[318,308],[215,327],[88,347],[5,358]],.57)
 a.bind('paint',edge(np.array([2191.6,2216.7]),1),[[405,281],[419,307]],.38)
 a.prior=lambda v:(v-a.c0)/np.array([18.,2.5,21.,.202,.036,.0028,240.])
 return a

if __name__=='__main__':
 aerial=aero(look([835.80791,35.26638,1101.32616],[957.54312,-14.66533,1149.15254],577.465,.0217)).solve()
 side=hillside(look([842,11,1080],[891,6,1132],1190)).solve()
 obs=dict(e013=errors(aerial),e012=errors(side))
 obs['e013']['size']=[780,439]
 obs['e012']['size']=[780,520]
 obs['e013']['capture_fov_y']=round(float(360/np.pi*np.arctan(260/aerial.a[6])),5)
 obs['error_units']='Working pixels. Count, median, maximum of nearest distances to the reprojected polyline, or direct offsets for paint ties.'
 Path('../docs/TurnNine06Survey.json').write_text(json.dumps(obs,indent=1)+'\n')
