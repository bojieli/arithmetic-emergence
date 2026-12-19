from pathlib import Path
import numpy as np,csv
from scipy.interpolate import CubicSpline
c=.712768189823743;v=.5337;rho=np.sqrt(1-v*v/c**2)
t=np.arange(81)*1.024
def read(path):
    a=np.fromfile(path+'.dat').reshape(-1)
    core=[];tap=[];i=0
    for j in range(2561):
        core.append(a[i:i+7]);i+=7
        if j%32==0:tap.append(a[i:i+3000].reshape(1000,3));i+=3000
    assert i==len(a)
    o=np.asarray(core)
    assert np.max(abs(o[:,0]-np.arange(2561)*.032))<1.e-9
    return o,np.stack(tap)
def measure(z,p):
    return (p,z[:,2],np.hypot(*z[:,:2].T))
def project(a):
    return a[:,0]+1j*a[:,1]
def at(a,X):
    n=a.shape[1];q=np.fft.fftfreq(n,320/n)*2*np.pi
    b=np.fft.fft(a,axis=1)
    return np.einsum('ikj,ik->ij',b,np.exp(1j*np.outer(160+X,q))).real/n
def compare(rest,b,m,a,index,kind,out):
    ref=CubicSpline(rest[:,0],rest[:,1:4])(t*rho)
    fixed=rest[::32,1:4]
    phase=lambda x:np.unwrap(np.angle(project(x)))
    Z=project(ref);Y=project(b)
    for l,r in [(16,64),(0,80),(16,40),(40,64)]:
        diff=lambda x:phase(x)[r]-phase(x)[l]
        interval=t[r]-t[l]
        out.writerow([index,kind,l,r,rho*diff(b)/diff(ref),diff(b)/diff(fixed),diff(b)/interval,diff(ref)/(interval*rho),rho*(diff(b)/diff(ref)-1),max(abs(phase(b)-phase(ref))),max(abs(b[:,2]-ref[:,2])),max(abs(abs(Y)/abs(Z)-1)),max(abs(Y-Z))/max(abs(Z))])
def run():
    print('rho',rho)
    with open('rates.csv','w') as f:
        out=csv.writer(f)
        out.writerow('tag kind frame0 frame1 ratio_matched ratio_lab moving_rate rest_rate difference phase_max scalar_max relative_amp_max relative_Z_max'.split())
        for k in (1,2):
            for tag in [str(k),'r.08_'+str(k),'r.04_'+str(k)]:
                file=Path(tag+'_boost.dat')
                if not file.exists() or file.stat().st_size!=2087416:continue
                a,x=read(tag+'_rest')
                for kind in (['boost','naive','noscalar'] if tag==str(k) else ['boost']):
                    b,y=read(tag+'_'+kind)
                    compare(a,b[::32,4:7],b,y,tag,kind,out)
                    if kind=='boost':
                        z=at(y,t*v)
                        print(tag,'tap error vs solver',max(abs(z-b[::32,4:7]).ravel()))
                        compare(a,z,b,y,tag,'taps',out)
if __name__=='__main__':run()
