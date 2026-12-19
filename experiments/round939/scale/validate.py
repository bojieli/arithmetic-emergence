from learn import *
from functools import lru_cache
sel=list(range(1,6))
@lru_cache(None)
def coeff(q):return learn(q,sel,151,.001)[0]
def signal(q,tag,n,k):
 iso='863/third' if q=='p' else '860/memory'
 def load(s,n):
  return np.load(f'../../round{s}_{q}200_.04_{n}_2.npy')[:,k]
 a=load(iso+'/isolated',1080);b=load(tag,n)
 v=CubicSpline(phase(a),np.arange(len(a)),extrapolate=False)(phase(b))
 x=features(b)-CubicSpline(np.arange(len(a)),features(a))(v)
 return v-np.arange(len(v)),x
def score_one(q,tag,n,k,windows):
 u,x=signal(q,tag,n,k)
 out=[]
 for lo,hi in windows:
  A,b=design2(u[lo:hi+1],x[lo:hi+1],hi-lo+1,sel)
  out.append([b[0],b[0]-A[0]@coeff(q)])
 return np.array(out)*1e6
def rms(x):return np.mean(np.array(x).reshape(-1,2)**2,axis=0)**.5
def assess(groups,k):
 E=[];I=[];S=[]
 for names,n,qs in groups:
  windows=[(540,712),(600,712)]+([(720,900),(900,1072)] if n==1080 else [])
  y=np.array([[score_one(q,name,n,k,windows) for q in qs] for name in names])
  assert np.isfinite(y).all()
  d=y[:,1:]-y[:,:1]
  e=d[0] if len(d)==1 else (d[0]-d[1])/2
  print(names[0],k,'individual RMS',rms(y),'signed contrast RMS',rms(d),'odd or single before after',e.round(3))
  I.extend(y.reshape(-1,2));E.extend(e.reshape(-1,2));S.extend(d.reshape(-1,2))
 print('overall',k,'individual',rms(I),'signed',rms(S),'odd or single',rms(E),'pass',rms(E)[1]<rms(E)[0]/2)
if __name__=='__main__':
 groups=[(['860/memory/pulse','865/reverse/reverse'],1080,'lm'),(['872/echo/echo','872/echo/opposite'],720,'lmp'),(['864/delay/early'],720,'lm'),(['856/weak/positive','856/weak/negative'],720,'lm')]
 for k in [0,1]:assess(groups,k)
