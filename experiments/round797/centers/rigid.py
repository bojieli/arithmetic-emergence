import numpy as np
from scipy.interpolate import interp1d
c=.712768189823743
z=np.load('../../round494/moving/weak.npz')
A=z['A']
x,y=np.indices((5,5));i=np.arange(25);opp=((-x)%5*5+(-y)%5).ravel()
lookup=np.searchsorted(i[i<=opp],np.minimum(i,opp))
# k=2 receives the +1 fundamental and conjugate -4 satellite
u=(A[:,1]+1j*A[:,2]);v=A[:,7]+1j*A[:,8]
amp=np.stack([u+v.conj(),-1j*float(z['w'])*(u-4*v.conj())])
multiplicity=np.bincount(lookup)/25
def densities(r):
    w=r/(.02*c)
    idx=np.floor(w).astype(int)
    a=amp[:,idx]*(1-(w-idx))[None,...,None]+amp[:,idx+1]*(w-idx)[None,...,None]
    return np.abs(a)**2@multiplicity
def run(dr,shift,scale):
    r=np.arange(0,49,dr)[:,None]
    z=np.arange(-1200,1201)[None,:]*.04
    p,v=densities(np.hypot(z-shift,r)/scale)
    for kind,pow in [('position',p),('both',p+v/.407**2)]:
        for R in [32,40,44]:
            x=0.
            for j in range(40):
                d=np.hypot(z-x,r)
                t=np.clip((R-d)/4,0,1)
                w=pow*r*t*t*(3-2*t)
                x=np.sum(z*w)/w.sum()
                if j==4:
                    output=x,w.sum()*2*np.pi*dr*.04,np.sqrt(np.sum(w*(r*r+(z-x)**2))/w.sum())
            if not shift:print('launch',dr,R,kind,*output)
            elif dr==2: print('volume',R,scale,shift,kind,output[0]/shift,x/shift)
        if shift and dr==2:
            for R in [28,36,42]:
                x=0.
                for j in range(40):
                    w=pow[0]*np.clip((R-abs(z-x))/.04+.5,0,1)
                    x=np.sum(z*w)/w.sum()
                    if j==5:X=x
                if kind=='position':print('axis',R,scale,shift,kind,X/shift,x/shift)
for dr in [1,2]:run(dr,0,1)
for scale in [1,1.07,1.15]:run(2,2,scale)
