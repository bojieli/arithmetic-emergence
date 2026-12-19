from neutral_run import *
jobs=[config('neutralLong',0,seed=4,h=2,dt=.2,T=100000),config('neutralHalfLong',0,seed=4,h=2,dt=.2,eps=5e-7,T=100000),config('neutralE',.1,seed=4,h=2,dt=.2,T=100000),config('neutralFineLong',0,seed=4,h=1,dt=.1,T=75000),config('neutralHalfStep',0,seed=4,h=2,dt=.1,T=75000)]
with ThreadPoolExecutor(5) as p:list(p.map(run,jobs))
