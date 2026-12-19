from invert import *
import json
from redact import get,score,r
labels=json.load(open('sealed.json'))['cases']
L,R=(np.array([complex(*b[k]) for b in labels]) for k in ('left','right'))
y=np.array([score(a) for a in get('')])[:,r==88].ravel()
def solve_windows(k,rad,n,order):
 def view(a):
    a=np.diff(a[:,rad],n=order,axis=0)
    return np.lib.stride_tricks.sliding_window_view(a,n-order,axis=0).transpose(0,1,4,2,3).reshape(len(a)-n+order+1,-1,2,a.shape[3])
 data=view(np.load('blind.npz')[k])
 z,p,m,o,i,b=np.moveaxis(view(np.load('cal.npz')[k]),3,0)
 def pin(a,b,ell):
    x=np.stack([a[:,:,ell],b[:,:,ell]],axis=-1)
    u=np.linalg.pinv(x)
    return u[:,0]+1j*u[:,1]
 u=pin(.5*(p-m),i-.5*(p+m),1)
 v=pin(o,o-2*b,0)
 dot=lambda a,b:np.einsum('tn,tnj->tj',a,b)
 D=dot(v,data[:,:,0])
 C=(.5*(p+m)-z)[:,:,1];E=(o-z)[:,:,1]
 rhs=data[:,:,1]-z[:,:,1,None]-E[:,:,None]*abs(D[:,None])**2
 S=dot(u,rhs)
 with np.errstate(over='ignore',invalid='ignore'):
    for _ in range(4):S=dot(u,rhs-C[:,:,None]*abs(S[:,None])**2)
    ae=np.maximum(abs(L-S+D),abs(R-S-D))
    te=abs(predict(S,D)-y)
    success=(ae<.02)&(te<.025)
 return success.mean(),success.all(1).mean(),np.median(ae),np.nanmax(ae),np.median(te),np.nanmax(te)
with open('windows.csv','w') as f:
 c=csv.writer(f);c.writerow('kind radius n order trial_pass all_pass med_A max_A med_ppm max_ppm'.split())
 for k in ['variance','intensity','raw']:
    for n in [2,3,4,8,16,32,64,128,256]:
        for rad,label in [(slice(1),'20'),(slice(1,2),'40'),(slice(None),'both')]:
            for order in [1,2]:
                if n-order<1 or (n-order)*(2 if label=='both' else 1)<2:continue
                c.writerow([k,label,n,order,*solve_windows(k,rad,n,order)])
