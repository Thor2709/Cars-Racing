"""Hugenholtz and Gerlach. Measured road and canopy anchors in the combined photo set."""
from camera_match import *
def bowl():
 # n087, 1080 x 558. Photo taken near the exit, beside the right rail.
 a=Camera(1080,558,[-132.,6.5,110.,-2.1,.017,0.,1220.])
 a.bind('roof corners',[[-100.55,23.87,-16.97],[-21.95,23.87,-16.97],[-100.55,20.72,-41.61]],
        [[354,157],[1019,156],[326,218]],1.)
 a.line('rear canopy',[[-100.55,20.41,-41.61],[-21.95,20.41,-41.61]],[[528,217],[854,214]],.75)
 ts=np.linspace(712.,861.,391)
 a.line('inner white',edge(ts,-1,-.073),
    [[149,481],[197,454],[296,428],[404,411],[581,395],[774,382],[988,367],[285,513],[803,534],[1048,537]])
 a.line('outer white',edge(ts,1,-.071),[[21,376],[130,364],[345,351],[596,338],[935,328]],.75)
 a.prior=lambda c:(c-a.c0)/[5.,.96,5.,.135,.024,.0026,158.]
 return a
def gerlach():
 # e005, looking into oncoming traffic, from outside the corner.
 a=Camera(1280,853,[-69.,12.88,129.,-2.941,-.059,0.,12015.])
 t1=np.linspace(395,563,401)
 a.line('left straight edge',edge(t1,1,-.077),[[3,205],[187,183],[346,156],[575,111],[757,62],[837,34],[827,30]])
 t2=np.linspace(419,606,481)
 a.line('centre kerb',edge(t2,-1,-.077),[[823,145],[680,191],[566,231],[491,268],[459,300],
            [461,325],[483,353],[656,433],[753,471],[886,508],[1071,553],[1267,596]])
 t3=np.linspace(552,650,291)
 a.line('inside white',edge(t3,1,-.077),[[2,615],[91,665],[177,706],[261,746],[313,773],[335,794],[307,817],[227,841]])
 # Kerb-end positions deliberately withheld for the independent check.
 a.prior=lambda c:(c-a.c0)/[2.5,.48,.91,.027,.005,.0019,422.]
 return a
