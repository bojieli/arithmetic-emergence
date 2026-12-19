import run
from run import *
def case(a,b,g=.001,direction=1,q=1,L=120):return (8,q,a,b,direction,1,g,L,.15,1,19.5)
jobs=[case(a,b)for a in range(-1,5)for b in range(-1,5)if a not in [2,-1]or a==-1 and b not in [-1,2]]
jobs.extend(case(a,b,0)for a in range(5)if a!=2 for b in range(5))
jobs.extend(case(2,b,direction=s,q=q,L=L)for s,q,L in [(-1,1,120),(1,-1,120),(1,1,180)]for b in range(5))
assert len(jobs)==63
run(jobs,'holdout')
import run as m
s=m.source().replace('cos(delta*z),D','cos(delta*z+.37),D').replace('cos(delta*mod(z+w-B))','cos(delta*mod(z+w-B)-.82)')
assert '.37),D' in s and 'B)-.82' in s
m.source=lambda:s
run([case(2,i)for i in range(-1,5)]+[case(-1,2),case(-1,-1)],'phases')
