from local import *
from ast import literal_eval
p=np.load('local.npz')
jobs=literal_eval(Path('localjobs.txt').read_text());out={}
for k,kw in extra().items():
 c=config(**kw);M,v=mode(*c['p']);w=v-np.roll(v,1,axis=-1)
 x,z=(int(t)for t in np.unravel_index(np.argmax(abs(w)),w.shape))
 pair=5*x+z,5*x+(z-1)%5
 B,S,F=[p[str(jobs[(j,c['d'],pair)])]*np.sign(w[x,z])for j in ids(c)if j[4]>=0]
 def cross(u):
  i=np.where((u[:-1]<0)&(u[1:]>=0))[0]
  return (i+u[i]/(u[i]-u[i+1]))*c['h']
 b,f=cross(B),cross(F)
 n=min(len(b),len(f));t=f[:n];dt=b[:n]-t
 early=(t>=16)&(t<=40);late=(t>=144)&(t<=192)
 A=.5*np.sum(bump(np.arange(-32,33))**2)*c['A']**2
 pred=A*np.maximum(t-96,0)**2/4
 if not early.any() or not late.any():
  print('FAIL',k);continue
 rel=dt[late]/pred[late];offset=np.median(dt[early])
 print(k,len(b),len(f),late.sum(),*['%.8g'%x for x in [offset,dt[late].min(),dt[late].max(),rel.min(),np.median(rel),rel.max(),np.median((dt[late]-offset)/pred[late]),max(abs(S))/max(abs(F))]])
 out[k]=dict(pair=pair,early=float(offset),cross=np.array([t,dt,pred]).T.tolist(),Ncombined=len(b),Nfree=len(f))
Path('cross.json').write_text(json.dumps(out,indent=2))
