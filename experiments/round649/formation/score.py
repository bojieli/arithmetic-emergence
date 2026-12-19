from run import *
from itertools import product
def split(a):
    z=a[:,0].astype(float)+1j*a[:,1]/.407
    return np.fft.fft(z.reshape(len(z),25,5,-1),axis=2)/5
def ip(u,v):
    return np.abs(np.sum(u.conj()*v,axis=(-2,-1)))**2/(norm(u)*norm(v))
def norm(z):
    return np.sum(np.abs(z)**2,axis=(-2,-1))
def diagnostics(a,h):
    z=split(a)
    ref=split(init[None,:,:,h:101:h])[0,:,2]
    pos=z[:,:,2]; neg=z[:,:,3]
    X,Y=np.unravel_index(np.arange(25),(5,5))
    stack=np.array([ref[(X+dx)%5*5+(Y+dy)%5]*np.exp(4j*np.pi/5*dx*Y[:,None]) for dx,dy in product(range(5),repeat=2)])
    ov=abs(pos.reshape(len(pos),-1)@stack.reshape(25,-1).conj().T)**2/(norm(pos)[:,None]*norm(ref))
    frac=norm(pos)/(norm(pos)+norm(neg))
    angular=ip(pos,ref)
    radial=ip(np.linalg.norm(pos,axis=1,keepdims=True),np.linalg.norm(ref,axis=0,keepdims=True))
    other=z.copy();other[:,:,0]-=other[:,:,0].mean(1,keepdims=True)
    content=norm(pos)/np.sum(abs(other)**2,axis=(1,2,3))
    return angular,radial,frac,content,ov
def score(file,stop=40000):
    d=np.load(file)
    h=int(d['h'])
    y=d['y']
    t,c,s,_,a,b,e,r=y.T
    m=(t>=stop-10000)&(t<=stop)
    late=(t>=stop-2000)&m
    early=(t<=stop-8000)&m
    u=np.unwrap(np.angle(c[m]+1j*s[m]))
    w=np.polyfit(t[m],u,1)[0]
    w_abs=abs(w)
    ticks=c[m]
    idx=np.where((ticks[:-1]>0)&(ticks[1:]<=0))[0]
    tc=t[m][idx]+2*ticks[idx]/(ticks[idx]-ticks[idx+1])
    rate=np.polyfit(tc,np.arange(len(tc))*2*np.pi,1)[0]
    if 'q' in d:
        q=d['q'][(stop-10000)//200:stop//200+1]
        ang,rad,plus,content=q[:,1:5].T;ov=q[:,5:]
    else:
        ang,rad,plus,content,ov=diagnostics(d['a'][(stop-10000)//200:stop//200+1],h)
    energy=b[m].mean()
    ratio=a[m].mean()/energy
    retention=b[late].mean()/b[early].mean()
    ok=(abs(energy/11.10617-1)<.15 and abs(ratio-.92656)<.10 and retention>=.9 and abs(rate-.407)<.0015)
    directional=min(ang.mean(),rad.mean(),plus.mean())>=.95
    z=dict(tag=file.stem,stop=stop,init50=a[0],E50=a[m].mean(),E100=energy,ratio=ratio,ret=retention,omega=rate,phaseW=w,ang=ang.mean(),best=ov.mean(0).max(),rad=rad.mean(),plus=plus.mean(),content=content.mean(),R=r[m].mean(),stdR=r[m].std(),minang=ang.min(),minrad=rad.min(),minE=b[m].min(),maxE=b[m].max(),weak=int(ok),branch=int(ok and directional))
    return z
def report(files,stop=40000):
    first=True
    for f in files:
        z=score(f,stop)
        if first:print(*z);first=False
        print(*['%.7g'%x if not isinstance(x,str) else x for x in z.values()])
if __name__=='__main__':report(sorted(Path('data').glob('*.npz')))
