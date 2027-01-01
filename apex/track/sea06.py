"""Fit n276 using the centre of nine linked sections of roadway.
Use a 1314 by 876 working copy and survey coordinates in metres.
"""
import json
from pathlib import Path
from crest06 import errors
from camera_match import *
from turn_nine06 import look
def coast(c=None):
 if c is None:c=look([1855.78279,452.03647,1423.9398],[1732.26739,405.79163,1376.97854],1671,.00192)
 a=Camera(1314,876,c)
 def line(name,lo,hi,q,w=1.,sgn=0):
  t=np.arange(lo,hi,3.)
  a.line(name,edge(t,sgn,-.073) if sgn else around(t),q,w)
 line('straight',-450,295,[[352,330],[502,334],[595,337],[714,340],[867,344],[996,347]])
 line('Tarzan',185,797,[[1007,347],[1029,349],[1046,354],[1037,360],[1003,364],[856,364],[778,370],[744,370],[661,349]])
 line('bank',705,1254,[[656,349],[623,348],[606,351],[593,356],[604,362],[687,391],[715,413],[768,491]])
 line('stadium',3010,3920,[[399,396],[331,406],[272,417],[212,424],[158,425],[134,418],[125,388],[135,366],[174,348],[246,332],[318,329]])
 line('descending',1244,1853,[[880,536],[966,550],[1009,572],[1069,628],[1105,665],[1125,698],[1113,728],[1078,751],[1034,766],[960,771],[897,766]])
 line('masters',1739,2151,[[925,769],[849,757],[770,745],[684,739],[587,736],[530,735],[494,721],[473,701],[465,671],[471,631],[501,596]])
 line('nine',2075,2430,[[484,614],[503,593],[535,575],[574,573],[617,585],[641,604],[678,631],[705,646],[764,669]])
 line('ten',2345,2710,[[735,659],[790,677],[846,673],[881,663],[891,645],[879,620],[847,582],[800,537]])
 line('eleven',2760,3320,[[660,457],[608,437],[527,414],[510,408],[538,390],[518,381],[498,379],[456,386],[401,396]])
 a.prior=lambda v:(v-a.c0)/np.array([75.,84.,124.,.09,.066,.006,89.])
 return a

if __name__=='__main__':
 a=coast().solve()
 info=errors(a)
 assert len(info['errors'])==9 and max(v[1] for v in info['errors'].values())<6
 Path('../docs/Scheivlak06Survey.json').write_text(json.dumps(info,indent=1)+'\n')
