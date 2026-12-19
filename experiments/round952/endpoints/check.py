import measure as m
import numpy as np
def fake(d,q):
 z=np.zeros((1081,2,3,10))
 z[:,:,:,3]=m.point(d,q)[0][0](np.arange(1081))[:,:,None]*np.array([1,-1])[None,:,None]*m.c
 z[:,:,:,6]=np.arange(1081)[:,None,None]*.4
 return z
m.rec=fake
for d in [240,300]:
 for q in 'wmp':print(d,q,m.solve(d,q,1,65))
