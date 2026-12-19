import numpy as np
from scipy.interpolate import CubicSpline
from pathlib import Path
import sys
from init import c
def extract(f,h):
 with open(f,'rb') as src:
    nr,nz,T,step,taps=np.fromfile(src,'i',5)
    z=(np.arange(taps)-taps//2)*h*step
    rows=[]
    for t in range(T+1):
        x=np.fromfile(src,'d',125*taps).reshape(25,5,taps)
        a=np.einsum('ijk,j->ik',x,np.exp(4j*np.pi*np.arange(5)/5))/5
        power=np.sum(abs(a)**2,axis=0)
        center=power@z/power.sum()
        width=np.sqrt(power@((z-center)**2)/power.sum())
        j=np.clip(int(np.floor(center/(h*step)))+taps//2,2,taps-4)
        sig=CubicSpline(z[j-2:j+4],a[:,j-2:j+4],axis=1)(center)
        rows.append((center,width,np.linalg.norm(sig),sig))
    assert not src.read(1)
 centers,widths,norms,vectors=map(np.asarray,zip(*rows))
 phase=np.r_[0,np.cumsum(np.angle((vectors[1:]*vectors[:-1].conj()).sum(1)))]
 assert np.isfinite(phase).all()
 return np.column_stack((np.arange(T+1),centers,widths,norms,phase))
def report(stem,h):
 x=extract(stem+'.dat',h)
 np.savetxt(stem+'.txt',x,fmt='%.12g')
 y=x[len(x)//4:]
 v,w=np.polyfit(y[:,0],y[:,[1,4]],1)[0]
 d=np.loadtxt(stem+'.log',usecols=(1,2,3,4,5))
 print(stem,'v/c',v/c,'w',w,'ratio407',w/.407,'pred',np.sqrt(1-(v/c)**2),'width',x[-1,2]/x[0,2],'norm',x[-1,3]/x[0,3],'3D ball',d[-1,3]/d[0,3],'rms',d[-1,4]/d[0,4],flush=True)
if __name__=='__main__':report(sys.argv[1],float(sys.argv[2]))
