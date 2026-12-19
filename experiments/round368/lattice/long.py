from batch import *
def task(name,R,N,T,**kw):
 kw.setdefault('exe','channel')
 return job(name,R,N,T,**kw)
jobs=[
 task('long16',16,230,8000),
 task('longbare16',16,230,8000,seed=0),
 task('long20',20,280,12400),
 task('longbare20',20,280,12400,seed=0),
 task('period16',16,230,800,bc=0,seed=0),
 task('period20',20,280,1240,bc=0,seed=0),
 task('isol16',16,420,360,bc=0,seed=0),
 task('isol20',20,610,516,bc=0,seed=0),
 task('widebare16',16,300,800,seed=0),
 task('widebare20',20,360,1240,seed=0),
 task('longfine16',16,230,8000,dt=.125),
 task('longwide16',16,290,8000),
 task('longsoft16',16,230,8000,damp=.2),
 task('longdouble16',16,230,8000,exe='channel64')]
from energy import panel
run(panel())
run(jobs)
