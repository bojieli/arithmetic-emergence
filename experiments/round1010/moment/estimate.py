import numpy as np
c=.712768189823743
C=.7186501259134437
h=.04
chi=np.load('../../round1003/screen/chi.npy',mmap_mode='r')
n=len(chi)
x=(np.arange(n)-n//2)*h+100
u=np.zeros(n)
v=np.zeros(n)
for d in [-1,1]:
    for tau,w in [(240,1),(450,-2),(660,1)]:
        y=np.clip(.5+(d*x/c-tau)/120,0,1)
        u+=-.004*d*w*y**3*(10+y*(-15+6*y))
        v+=-.004*d*w*.25*y*y*(1-y)**2
def D(a):return (np.roll(a,-1)-np.roll(a,1))/(2*h)
z=h*chi.mean(1)
z2=(h*h)*np.mean(chi*chi,axis=1)
def estimate(s):
    # mass and displacement projected on a neutral mode
    U=u+s*z*D(u)
    V=v+s*z*D(v)
    mom=1e6*h*V.sum()/(2*C)
    mass=1e6*h*U.sum()/(2*C)
    first=-1e6*h*np.dot(abs(x),V)/(2*C*C)
    corr=-1e6*h*np.dot(np.sign(x),z*v+s*z2*D(v))/(2*C*C)
    print('screened',s,'slope',mom,'displacement',mass,'first',first,'correction',corr,'pred',mass+920*mom+first+corr)
estimate(1)
estimate(0)
from scipy.integrate import cumulative_trapezoid
def odd(folder):
    a,b=[np.fromfile('../../'+folder+'/998'+tag+'.dat').reshape(961,13,125)[:,5].mean(1) for tag in ('plus','minus')]
    return (a-b)*.5e6
obs=odd('round1003/screen')-odd('round996/neutral')
age=cumulative_trapezoid(obs,initial=0)
du=z*D(u);dv=z*D(v)
p=1e6*h*dv.sum()/(2*C)
b=1e6*h*(du.sum()-abs(x)@dv/C)/(2*C)
t=np.arange(961)
for l,r in [(760,800),(800,880),(880,960),(920,960)]:
    k=slice(l,r+1)
    pred=p*t[k]+b
    print('window',l,r,'pred, observed, residual, rms',pred.mean(),age[k].mean(),(age[k]-pred).mean(),np.mean((age[k]-pred)**2)**.5)
