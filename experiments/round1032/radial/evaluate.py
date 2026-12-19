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
        f=Path(folder)/f"{tag}_{q}200_{h}_720_{1 if folder=='.' else 2}"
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
if __name__=='__main__':
    for j in [1,0,2]:
        a=run('../../round990/offset',j=j)
        b=run('.',j=j)
        print('difference',b-a,'extrapolated',(4*b-a)/3)
        if j==1:print('stable',abs((b-a)[0,2:4])<2,'persists',abs(b[0,2:4])>2)
        run('.',j=j,vol=True)
