from pathlib import Path
from functools import lru_cache
import numpy as np,sys,csv
from scipy.integrate import cumulative_trapezoid
sys.path.insert(0,'../../round779/equal')
from init import profile,c
t=np.arange(721)
def windows(D):
    a=round(D/c)
    return [(480,720),(540,720),(600,720),(660,720),(480,550),(390,440),(a-40,a+40)]
def slope(y,i,j):
    z=t[i:j+1]-(i+j)/2
    return z@y[i:j+1]/(z@z)
def I(y):
    return cumulative_trapezoid(y,initial=0)
def path(k,D,h):
    src={ 'w':'767/late','m':'767/late','p':'779/equal','iso':'766/late','pair':'766/late','mw':'767/late','pw':'779/equal'}[k]
    return Path('../../round'+src)/f"tour_{k}{D if k!='iso' else ''}_{h}_720_2.txt"
@lru_cache(None)
def load(p):
    a=np.loadtxt(p)
    assert np.isfinite(a).all()
    return a
def track(k,D,h,r=36,s=0):
    a=load(path(k,D,h))
    y=a[(a[:,2]==r)&(a[:,1]==s)]
    assert np.array_equal(t,y[:,0])
    return y
@lru_cache(None)
def radial(k):
    Q,u=profile({'M':'mixed','P':'pure','W':'weak'}[k])
    r=c*.02*np.arange(u.shape[-1])
    cutoff=np.clip((96-r)/16,0,1)
    a=(u[0]*np.exp(4j*np.pi*np.arange(5)/5)[None,:,None]).mean(axis=1)
    w=np.sum(abs(a)**2,axis=0)*(r*cutoff**3*(10-15*cutoff+6*cutoff**2))**2
    keep=w>0
    return Q,r[keep],w[keep]/w.sum()
@lru_cache(None)
def kernel(k,scale):
    _,r,w=radial(k)
    b=scale*r/c
    j=np.arange(-int(np.ceil(b.max())),int(np.ceil(b.max()))+1)
    # integral of linear hat functions over symmetric interval
    def F(x):
        return np.where(x<0,.5*np.clip(x+1,0,1)**2,1-.5*np.clip(1-x,0,1)**2)
    y=np.sum((F(b[:,None]-j)-F(-b[:,None]-j))*(w/(2*b))[:,None],axis=0)
    assert abs(y.sum()-1)<1e-12
    return y
def blur(a,k,scale):
    if not scale:return a
    b=kernel(k,scale);m=len(b)//2
    return np.convolve(np.r_[np.zeros(m),a,np.full(m,a[-30:].mean())],b,'valid')
def spherical(a,D):return a/D+np.gradient(a)/c
def predict(k,D,h,kind):
    a=track('w',D,h)
    H=-a[:,7];G=-a[:,9]
    if k=='W':B,J=H,G
    else:
        key='M' if k=='proxyP' else k
        b=track(key.lower(),D,h,s=1)
        q=radial('P')[0]/radial('M')[0] if k=='proxyP' else 1.
        B,J=-b[:,7]*q,b[:,9]*q
    if kind=='sphere':G,J=spherical(H,D),spherical(B,D)
    scale={'small':.75,'body':1.,'large':1.25}.get(kind,0)
    receiver='P' if k=='proxyP' else k
    smooth=lambda a:blur(a,receiver,scale)
    ret=lambda a:np.interp(t-D/c,t,a,left=0.)
    g=smooth(G)
    v=c*c*I(g);x=I(v)
    u=c*c*I(blur(J,'W',scale))
    source=smooth(H*ret(u)/c+spherical(H,D)*ret(I(u)))
    return dict(probe=smooth(H),move=g*x,kin=.5*(v/c)**2,source=source)
def write(rows,f):
    with open(f,'w') as fp:
        w=csv.DictWriter(fp,fieldnames=rows[0].keys());w.writeheader();w.writerows(rows)
if __name__=='__main__':
    for k in 'WMP':
        q,r,w=radial(k)
        print(k,q,'RMS r',np.sqrt(w@(r*r)),'time width',np.sqrt(w@(r*r)/3)/c)
    rows=[]
    for h in ['.04','.08']:
        for D in [200,240]:
            keys=['W','M','proxyP']+(['P'] if path('p',D,h).exists() else [])
            for kind in ['point','sphere','body','small','large']:
                for k in keys:
                    components=predict(k,D,h,kind)
                    for i,j in windows(D):
                        y={u:-1e6*slope(I(q),i,j) for u,q in components.items()}
                        row=dict(h=h,D=D,kind=kind,k=k,i=i,j=j,**y,total=sum(y.values()))
                        rows.append(row)
                        if i==480 and j==720 and kind in ['point','body']:print(*list(row.values())[:4],*(f'{v:.4f}' for v in list(row.values())[6:]))
    write(rows,'predictions.csv')
