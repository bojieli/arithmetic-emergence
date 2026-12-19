from rank import *
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'round443/inverse'))
from world import instrument
base=instrument('orig')
# source ordered x,y,w,z in world.py. Convert rank.py order x,y,z,w -> x,y,w,z
def convert(a):
    return a//25*25+(a%5)*5+(a//5)%5
pairs=np.arange(4)[:,None]*125+np.array([0,1])
sel=np.stack([convert(p[pairs]) for p in group()])
def delta(X):
    gap=X[sel[:,:,0]]-X[sel[:,:,1]]
    values=(gap[:,[1,2,3,0]]*gap[:,[2,3,0,1]]*gap[:,[3,0,1,2]]).ravel()
    return np.bincount(sel[:,:,1].ravel(),values,625)-np.bincount(sel[:,:,0].ravel(),values,625)
def run(X,dt,k,t):
    def acc(X):return base(X)+k*delta(X)
    prev=X
    cur=prev+dt**2*acc(prev)/2
    for _ in range(1,round(t/dt)):
        prev,cur=cur,2*cur-prev+dt**2*acc(cur)
    return cur
if __name__=='__main__':
    print('representatives',len(np.unique(sel.reshape(10000,-1),axis=0)))
    for ids in [[1],[1,2],[1,2,3]]:
        X=np.ones(625)
        X[np.array(ids)*125]+=.125
        print(ids,'max initial',abs(delta(X)).max(),'local initial',delta(X)[0])
        for rate in (32,64,128):
            a=run(X,1/rate,0,2)
            b=run(X,1/rate,1/4096,2)
            print(rate,'t=2 max',abs(b-a).max(),'at o',b[0]-a[0])
