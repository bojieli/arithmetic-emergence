import numpy as np,glob
from scipy.signal import savgol_filter
T0={'pure':731.5195,'mixed':706.9575,'weak':1731.493}
B={'pure':-.01388642,'mixed':-.01043696,'weak':-.005138759}
def smooth(P):
  t=np.arange(-50,51); w=2*np.pi/P
  return (t@np.sin(w*t))/(w*(t@t))
def run(f,g):
  a,b=np.load(f),np.load(g)
  name=f.split('/')[-1].split('_')[0]
  i=slice(200,-50)
  t=np.arange(len(a['peak']))[i]
  vel=lambda x:savgol_filter(x,101,1,deriv=1)[i]
  for x,u,w in [('peak','amp','phase'),('centroid','ac','pc')]:
    v=np.polyfit(t,a[x][i],1)[0]
    P=T0[name]/np.sqrt(1-v*v)
    k=B[name]*smooth(P)/smooth(T0[name])
    z=2*np.pi*t/P
    X=np.stack([np.ones_like(t),t-t.mean(),np.cos(z),np.sin(z)],axis=1)
    amp=np.log(a[u]/b[u])[i]
    rate=vel(a[w])/vel(b[w])/np.sqrt(1-vel(a[x])**2)-1
    ca,cr=np.linalg.lstsq(X,np.stack([amp,rate],axis=1),rcond=None)[0].T
    rel=complex(*cr[2:])/complex(*ca[2:])
    detrend=lambda y:y-X[:,:2]@np.linalg.lstsq(X[:,:2],y,rcond=None)[0]
    score=lambda y,p:1-np.mean(detrend(y-p)**2)/np.mean(detrend(y)**2)
    print(f.split('/')[-1][:-10],x,*['%.6g'%y for y in [v,P,len(t)/P,np.linalg.norm(ca[2:]),score(amp,X@ca),k,rel.real,rel.imag,np.linalg.norm(cr[2:])*1e6,score(rate,k*X@ca),score(rate,X@cr)]])
print('run track v T cycles A R2A kpred kreal kimag rateppm R2pred R2free')
for g in sorted(glob.glob('../../round518/breath/r503_*/*_rest_*.trace.npz')):
  for mode in ('kick','slow','boost'):
    f=g.replace('rest',mode)
    if glob.glob(f):run(f,g)
