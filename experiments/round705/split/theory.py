import numpy as np
from scipy.interpolate import CubicSpline
def prediction(profile,speed):
 d=np.load(profile+'.npz');r,X,w=d['r'],d['X'],float(d['w'])
 G=CubicSpline(np.r_[-r[0],r],np.concatenate([X[:1],X]),axis=0)(r,1)
 h=r[1]-r[0]
 W=4*np.pi*r*r*h
 tail=(1-X[-1,:,0].mean())*r[-1]
 gs=W@(G[:,:,0].mean(axis=1)**2)/2+2*np.pi*tail**2/(r[-1]+h/2)
 q=4*np.pi*tail
 f=2*gs/(3*q)
 return q,gs,f,speed**2/(1+(speed**2-1)*f)
if __name__=='__main__':
 import glob
 print('tag Q G0 fraction alpha tilt')
 for path in sorted(glob.glob('[AB]*npz')):
    p=path[:-4]
    s=float(p.lstrip('ABc'))
    q,g,f,a=prediction(p,s)
    print(p,q,g,f,a,a/s**2)
