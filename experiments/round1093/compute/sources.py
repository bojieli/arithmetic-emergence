import numpy as np,itertools,sys,subprocess
from pathlib import Path
base=Path(__file__).resolve().parent
sys.path.insert(0,str(base.parents[1]/'round718/mixing'))
from cell import M,indices,steps,b,G,H
V=np.linalg.eigh(M)[1]
v=V[:,1:11]@V[0,1:11]
v/=np.sqrt(np.mean(v*v))
ids=np.stack([np.where(row<0)[0]for row in M]).astype('i')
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
if __name__=='__main__':
    pilot=np.array([np.ones((1,125))*.50803849,b[None,:]])
    y=execute('./pilot',pilot,[(0,9.,9.,.82),(0,9.,9.4,.82)],inv=10,rate=20)
    for j in range(2):
        for x in y[j]:
            f=np.array([np.ones(4),sign[:,0],sign[:,1],sign.prod(1)])@x[:,0]/4
            print(j,'neutral Walsh row norms',np.linalg.norm(f,axis=1),'xor peak',np.max(abs(f[-1])), 'massive',abs(x[:,1]).max())
