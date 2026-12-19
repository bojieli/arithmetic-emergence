# Kinematic sanity check on temporal harmonics of the strongest carrier, fourth-order radial mesh.
import numpy as np
x=np.arange(5);U=np.roll(np.eye(5),1,axis=1)
w=.405
M=lambda k,q:(np.diag(4-2*np.cos(2*np.pi*(k*x+q)/5))-U-U.T)/8
for q in [0,1]:
 for k in [0,1,2]:
    eig=np.linalg.eigvalsh(M(k,q))
    counts=[]
    for h,dt in [(1,.1),(2,.1),(2,.2)]:
        g=(2*np.sin(np.arange(1,6)*w*dt/2)/dt)**2
        d=g[:,None]-eig
        counts.append(((d>=0)&(d<=16/(3*h*h))).sum(axis=1))
    print('q',q,'k',k,'propagating channels j=1…5 for (1,.1),(2,.1),(2,.2):',*counts)
