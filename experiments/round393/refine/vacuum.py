"""Fixed phase gradient vacuum control on the commuting axis."""
import numpy as np
from pathlib import Path
import json
j=np.array([1,4,6,9,11,14,16])
a=np.array([73920,13860,-9240,-2464,2016,264,-231])/312500
def mode(k,h,m,dt):
 v=2-2*np.cos(5*k*h)
 M=a@(1-np.cos(j*k*h))
 G=(v/25+v*v/300)/h**2
 dM=a@(j*h*np.sin(j*k*h))
 dG=(1/25+v/150)*10*np.sin(5*k*h)/h
 L=m*m+M+G
 om=2*np.arcsin(.5*dt*np.sqrt(L))/dt
 return om,(dM+dG)/(2*np.sqrt(L)*np.sqrt(1-.25*dt**2*L))
for i in [1,2]:
 d=Path(f's{i}')
 m=np.fromfile(d/f'profile{i}.bin',dtype=np.float64,count=1)[0]
 k=json.loads(next(d.glob('h540*dt250_v31*.json')).read_text())['args'][12]
 for dt in [.25,.125]:
    for n in [540,600,700]:
        h=540/n
        om,v=mode(k,h,m,dt)
        eps=1e-6
        fd=(mode(k+eps,h,m,dt)[0]-mode(k-eps,h,m,dt)[0])/(2*eps)
        assert abs(v-fd)<1e-8
        print(i,k,m,dt,n,om,v)
