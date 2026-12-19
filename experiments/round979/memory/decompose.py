import numpy as np,sys
sys.path.insert(0,'../../round941/intrinsic')
from integrate import table,phase,V,coeff,interp,emit,cumulative_trapezoid,iso,record
from scipy.interpolate import CubicSpline
_,cal=table(0,'project','ellipse')
t=np.arange(1081)
def split(x,q):
 f=interp(*cal[q],phase(x,'project'))
 g=(V.features(x)[:,1:]-f[:,1:])@coeff(q)
 c=f[:,0]
 lin=-cumulative_trapezoid(g,c,initial=0)
 non=cumulative_trapezoid(g**2/(1+g),c,initial=0)
 np.testing.assert_allclose(c+lin+non,emit(x,q,cal,coeff)[:,1],atol=2e-10,rtol=0)
 return np.c_[c,c+lin,c+lin+non]
def read(q):
 b=split(iso(q,0),q)
 spl=[CubicSpline(b[:,j],t,extrapolate=False) for j in range(3)]
 out=[]
 for tag in ['pair','inverse']:
  r=split(record('938/triple/'+tag,q,0,1080),q)
  a=np.array([s(x)-t for s,x in zip(spl,r.T)]).T*1e6
  assert np.isfinite(a[:1073]).all()
  out.append(a)
 return np.array(out)
print('q lo mean raw linear-only full extra reciprocal, late slope all 3')
for q in 'lmp':
 try:y=read(q).mean(0)
 except FileNotFoundError:continue
 for lo,hi in [(155,707),(708,788),(789,869),(870,950),(951,1031),(992,1072)]:
  u=t[lo:hi+1]
  a=y[u].mean(0)
  print(q,lo,*np.round(np.r_[a,a[2]-a[1],np.polyfit(u,y[u],1)[0]],5))
