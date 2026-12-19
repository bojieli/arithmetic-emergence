import numpy as np
from pathlib import Path
def run(f):
 name,h,dt=f.stem.split('_');h=float(h);dt=float(dt)
 z=np.loadtxt(f,skiprows=1)
 assert len(z)==15003
 for l in [0,1,2]:
    t,r,E,S,D,H,P,Q,J,A,U,L,low=z[l::3].T
    mean=lambda x:np.trapezoid(x,t)/10000
    end=lambda x:(x[-1]-x[0])/10000
    m=mean(E)
    yield np.array([80+l*40,m,(mean(S)-m)/m,-end(D)/m,-mean(H)/m,(mean(S+H-E)+end(D))/m,dt*dt/8*mean(L)/m,mean(Q)/m-1,mean(A)/m-1,(mean(Q-S)-end(P))/m])
if __name__=='__main__':
 for file in sorted(Path('.').glob('*_*.txt')):
    print(file,'r E S/E-1 end stress residual dtPred Q/E-1 A/E-1 Gauss')
    try:
        for v in run(file):print(*v.round(9))
    except AssertionError:print('waiting')
