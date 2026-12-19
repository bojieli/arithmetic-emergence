from score import *
from pathlib import Path
def read(r,src,tag,k,v,h):
 with np.load(r+'-'+tag+'.npz') as raw:p,q=raw['p'],raw['q']
 origin=h*np.floor(v*T/h+.5)
 def point(x):return sample(q,(x-origin)*.5/h)
 ref=np.load('../../round'+src+'/compact/'+tag+'-modes.npz')['nominal']
 np.testing.assert_allclose(point(v*T),ref[:,k]+1j*ref[:,k+1],atol=1e-10)
 if k and r in ['1147','1138','1148']:
  grid='middle' if r=='1148' else 'half'
  old=np.load('../../round1143/recenter/readings/'+grid+tag+'.npz')
  np.testing.assert_allclose(p,old['causal'],rtol=0,atol=1e-9)
  np.testing.assert_allclose(point(p),old['causalq'],atol=1e-10)
 return p,point
def study(v,h,keys):
 src={}
 for name,items in zip('LW',keys):
  src[name]=[read(r,path,tag,5 if name=='W' else 0,vel,h) for (r,path,tag),vel in zip(items,[0,v])]
 for b in [None,0,.5,.75,1]:
  print(v,h,b,flush=True)
  paths=[T*0,T*v] if b==None else [(1-b)*src['L'][i][0]+b*src['W'][i][0] for i in (0,1)]
  R=[]
  for i,p in enumerate(paths):
   assert max(abs(np.diff(p)))<.651 and max(abs(p[14:]-p[:-14]))+4*h<14
   for k in src:assert max(abs(p[480:]-src[k][i][0][:-480]))+160<480
   R.append(np.r_[0,np.cumsum(np.sqrt(1-np.diff(p[:-14])**2))])
  S,U=R;Y={}
  for k in src:
   P=[]
   for p,(_,f) in zip(paths,src[k]):
    q=f(p)[:-14];phi=-np.unwrap(np.angle(q));phi-=phi[0]
    assert min(abs(q[2000:]))/abs(q[0])>.05 and min(np.diff(phi))>0 and max(np.diff(phi))<np.pi
    P.append(phi)
   Y[k]=PchipInterpolator(P[0],S,extrapolate=False)(P[1])
   assert np.isfinite(Y[k]).all()
  for k,r in [*Y.items(),('W-L',Y['W']-Y['L']+U)]:
   c=scan(r,U,1000);f=scan(r,U,3000)
   print(k,'whole',round(1e6*((r[-1]-r[2000])/(U[-1]-U[2000])-1),4),'peak',round(c['worst'],5),c['i'],c['j'],c['bad'],c['n'],'long',round(f['worst'],5))
if __name__=='__main__':
 if sys.argv[1]=='half':
  study(.3,.5,[[('1141','1137/spatial','rest'),('1137','1137/spatial','axial')],[('1147','1138/spatial','rest'),('1138','1138/spatial','axial')]])
 else:
  v=float(sys.argv[1])
  study(v,2/3,[[('1159','1159/space','rest'),('1159','1159/space','axial') if v==.3 else ('1159b','1159/fast','wide')],[('1148','1148/space','rest'),('1148','1148/space','axial' if v==.3 else 'wide')]])
