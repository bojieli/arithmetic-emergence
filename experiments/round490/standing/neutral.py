from run import *
jobs=[config('neutral',0,seed=4,h=2,dt=.2,T=50000),config('neutralhalf',0,eps=5e-7,seed=4,h=2,dt=.2,T=50000),config('neutral01',.1,seed=4,h=2,dt=.2,T=50000),config('neutral05',.5,seed=4,h=2,dt=.2,T=50000),config('neutralR',1,seed=4,h=2,dt=.2,T=50000),config('neutralfine',0,seed=4,h=1,dt=.1,T=20000)]
with ThreadPoolExecutor(6) as p:list(p.map(run,jobs))
