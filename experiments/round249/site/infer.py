"""No keys or dimension labels enter this observer."""
from signals import *
import json
bank,H,large=matrix()
def observe(u):
 best=sorted((distance(u,v),p) for p,v in bank.items())
 err,key=best[0]
 candidate=key if err<=1e-10<best[1][0] else None
 # Time-convention control. Half first kick at n=0.
 mean=(1-u[1])*b0/.02
 second=(u[2]-u[1]+.04*(1+.5/b0**2)*mean)*b0/(.02*.04)
 count=18*(k*k+J*J)/(second-mean*mean)
 return dict(best=key,worst=err,next=best[1][0],accepted=candidate,forecast=distance(u,bank[key],81,120),nominal=count)
for z in rows('record.txt'):print(json.dumps(observe(z)))
