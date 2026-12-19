from core import *
from scipy.interpolate import CubicSpline
import subprocess
from pathlib import Path
def evo(args):
    mode,tag,w,h,dt,T,cut,edge=args;w=float(w);h=float(h);dt=float(dt);cut=float(cut)
    path='_'.join(args)
    if tag=='switch':X,r=seed(w,h,200,mode,1.)
    else:
        d=np.load(tag+'_'+str(w)+'.npz')
        X=d['X'];r=d['r']
    rr=(np.arange(round(300/h))+.5)*h
    A=CubicSpline(np.r_[-r[0],r],np.concatenate([X[:1],X]),axis=0)(rr.clip(max=r[-1]))
    A[rr>r[-1]]=0;A[rr>r[-1],:,0]=1
    U=q.coeff(A.shape[-1]//2);B=A@U.T
    z=np.arange(5)*4*np.pi/5
    x=B[:,:,0,None].real.copy()*np.ones(5);p=x*0
    for j in range(1,len(U)//2+1):
        v=B[:,:,j,None]*np.exp(1j*j*z)
        if j>=2:v*=np.cos(.5*np.pi*np.clip((rr-cut)/20,0,1))[:,None,None]**2
        x+=2*v.real;p+=2*j*w*v.imag
    np.array([x,p]).transpose(0,2,3,1).tofile(path+'.bin')
    with open(path+'.txt','wb') as out:
        subprocess.run(['./e'+str(round(300/h)),mode,'orig',str(h),str(dt),'0',T,edge,path+'.bin'],stdout=out,check=True)
if __name__=='__main__':evo(sys.argv[1:])
