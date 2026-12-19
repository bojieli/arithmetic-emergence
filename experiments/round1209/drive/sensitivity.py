from score import *
def traces(w,l,h,j,mode,dense=False):
 a=[];T=[];t=np.arange(128,208.01,.25)
 o=6 if mode=='energy' else 10
 for k in (1,2):
  def load(n):
   p=filename(k,w,n,h,j)
   return np.loadtxt(p if not dense else p.replace('.dat','.dense'))
  d=load(l);r=load('rest')
  n=2 if dense else 1
  def phase(z):
   a=-np.unwrap(np.angle(z[:,o+1]+1j*z[:,o+2]));return a-a[0]
  age=PchipInterpolator(phase(r),r[:,0])(phase(d))
  tau=np.r_[0,np.cumsum(np.sqrt((.25/n)**2-(np.diff(d[:,o])/c)**2))]
  a.append(age[512*n:832*n+1:n]);T.append(tau[512*n:832*n+1:n])
 return np.array(a),np.array(T)
def compare(w,l,mode,tag,q,r):
 a,A=traces(w,l,*q[:2],mode,q[2]);b,B=traces(w,l,*r[:2],mode,r[2])
 i,k=np.where(np.min([t[None,:]-t[:,None] for t in [*A,*B]],axis=0)>=32)
 def D(t):return t[:,k]-t[:,i]
 d=1e6*(D(a)/D(A)-D(b)/D(B))
 return dict(w=w,name=l,mode=mode,test=tag,n=len(i),first=top(d[0]),second=top(d[1]),gap=top(d[1]-d[0]))
rows=[]
for w in [12,24]:
 for mode in ['energy','intensity']:
  for l in ['full','square']:
   for tag,q,r in [('mesh1',(.25,4,0),(.125,4,0)),('mesh2',(.125,4,0),(.0625,4,0)),('cadence',(.125,4,0),(.125,4,1)),('dt',(.25,4,0),(.25,8,0))]:
    if (tag=='cadence' and w!=12) or (tag=='dt' and l!='full'):continue
    rows.append(compare(w,l,mode,tag,q,r))
save('sensitivity',rows)
