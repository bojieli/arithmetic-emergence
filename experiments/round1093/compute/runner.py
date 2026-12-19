import numpy as np,itertools,sys,subprocess
from pathlib import Path
base=Path(__file__).resolve().parent
v=np.load('media.npz')['v'];ids=np.load('media.npz')['ids']
sign=np.array([[-1,-1],[-1,1],[1,-1],[1,1]])
def make(n,inv,x,k):
    X=(np.arange(n)-n//2)/inv
    p=X[None,:]-np.array(x)[:,None]
    a=np.cos(k*p)*np.cos(np.minimum(abs(p)/5,1)*np.pi/2)**2*(abs(p)<5)
    return a*np.sqrt(2*inv*.014/np.sum(a*a,axis=1))[:,None]
def execute(exe,media,scenarios,lin=0,inv=50,rate=100,polar=v,control=0):
    n=80*inv; nt=72;L=media.shape[1];m=4*len(media)
    data=[np.array([n,L,nt,rate,m,len(scenarios),lin,inv],'i').tobytes(),ids.tobytes(),polar.tobytes()]
    for phase,a,b,k in scenarios:
        table=np.roll(media,int(phase),1).transpose(0,2,1)
        data.append(np.repeat(table,4,axis=0).tobytes())
        w=make(n,inv,[-a,b],k)
        assert np.sum(abs(w[0]*w[1]))==0
        if control:w[1]=0
        data.append(np.tile(sign@w,(len(media),1)).tobytes())
    r=subprocess.run([exe],input=b''.join(data),stdout=subprocess.PIPE,check=True)
    y=np.frombuffer(r.stdout,'d').reshape(len(scenarios),nt+1,len(media),4,2).transpose(2,0,3,4,1)
    assert np.isfinite(y).all() and abs(y).max()<2
    return y
