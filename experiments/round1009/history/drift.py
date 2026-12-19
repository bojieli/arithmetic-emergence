from pathlib import Path
import sys,numpy as np
sys.path.insert(0,'../../round957/volume')
from score import center,c
def trajectory(n,q):
    name={969:'walk',990:'offset',985:'finewalk',1004:'body',1000:'time'}[n]
    h='.02' if n==985 else '.04'
    root=f'../../round{n}/{name}/rest_{q}200_{h}_720_2'
    rec=np.loadtxt(root+'.txt').reshape(721,2,3,10)[:,0]
    x=rec[:,:,3]
    if Path(root+'.vol.npy').exists():
        x=np.column_stack([x,center(np.load(root+'.vol.npy',mmap_mode='r'),36,2)])
    x=x/c
    print(n,q,'initial',x[0],'end',x[-1])
    def fit(i,j):
        k=np.arange(i,j+1)
        t=k-k.mean()
        p=2*rec[k,1,6]
        A=np.stack([np.ones(len(t)),t,np.sin(p),np.cos(p),t*np.sin(p),t*np.cos(p)],1)
        return np.linalg.lstsq(A,x[k],rcond=None)[0][:2]
    for i in range(0,720,120):
        y,v=fit(i,i+120)
        print(i,'R36 center',round(y[1],6),'speed x1e6',np.round(1e6*v,2))
    w=np.arange(720)
    block=np.arange(0,720,120)
    y=np.array([fit(i,i+120)[0] for i in block])
    poly=np.polyfit(block[:3]+60,y[:3],2)
    late=np.polyval(poly[:,1],block[3:]+60)
    print('early acceleration x1e6',poly[0]*2e6,'R36 late position quadratic error',late-y[3:,1])
if __name__=='__main__':
    for q in 'lmp':trajectory(969,q)
    trajectory(990,'p')
