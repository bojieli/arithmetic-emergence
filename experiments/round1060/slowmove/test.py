import numpy as np,sys
from pathlib import Path
from scipy.interpolate import CubicSpline
sys.path.insert(0,'../../round957/volume')
from score import demod,c,center
from estimate import mode
t=np.arange(480,681)
def slope(x):return np.polyfit(t,x[t],1)[0]
def run(folder,q='p',h='.04',j=1,vol=False):
    def read(tag):
        f=Path(folder)/f'{tag}_{q}200_{h}_720_2'
        if folder=="." and tag=="rest":f=Path(roots[q])/f.name
        a=np.loadtxt(str(f)+'.txt').reshape(721,2,3,10)[:,0,j]
        x=center(np.load(str(f)+'.vol.npy',mmap_mode='r'),[28,36,42][j],2) if vol else a[:,3]
        z=mode(np.load(str(f)+'.npy')[:,1])
        return slope(demod(x/c,a[:,6])[0]),[a[:,6],np.unwrap(np.angle(z@z[0].conj()))]
    v0,p=read('rest')
    def rates(tag):
        v,b=read(tag)
        a=np.array([slope(CubicSpline(r,np.arange(721),extrapolate=False)(y)-np.arange(721))*1e6 for r,y in zip(p,b)])
        pred=1e6*(np.sqrt((1-v*v)/(1-v0*v0))-1)
        return np.r_[v-v0,pred,a,a-pred]
    a,b=rates('plus'),rates('minus')
    odd=(a-b)/2
    even=(a+b)/2
    assert np.isfinite(odd).all()
    print(folder,q,j,vol,'rest',v0,'odd',odd,'even',even)
    return np.array([odd,even])
roots={'p':'../../round990/offset','m':'../../round1046/mixed'}
for q,base in roots.items():
 for lo in [480,520]:
    t=np.arange(lo,681)
    for j,vol in [(1,False),(1,True),(0,False),(2,False)]:
        print(q,lo,j,vol)
        a,b=[run(r,q,j=j,vol=vol) for r in [base,'.']]
        print('changes',b-a,'pass',abs(b[0,5])<.5*abs(a[0,5]),abs(b[0,0]/a[0,0]-1)<.01,abs(b[1,5])<2)
