from test import *
def perturb(A,B,matrix,x,r,sigma,eps):
 h=np.max(abs(A-B).sum(axis=1));b=np.max(abs(B).sum(axis=1))
 dM=np.sqrt(8)*b*eps
 dy=2*h*eps
 if dM>=sigma:return math.inf
 dx=(dy+dM*np.linalg.norm(x))/(sigma-dM)+dM*np.linalg.norm(r)/(sigma-dM)**2
 return h*eps+np.sqrt(2)*b*eps*np.linalg.norm(x)+(np.linalg.norm(matrix[4:],axis=1).max()+np.sqrt(2)*b*eps)*dx
def tol(z,A,B,gain):
 y=(A-B)@z[0];M=(B@z[1:].T)*gain
 x,_,rank,s=np.linalg.lstsq(M[:4],y[:4],rcond=None)
 if s[-1]<1.e-10:return None
 err=y-M@x
 v=float(max(abs(err[4:])))
 gap=abs(v-threshold)
 lo=0.;hi=.1
 for _ in range(70):
  mid=.5*(lo+hi)
  if perturb(A,B,M,x,err[:4],s[-1],mid)<gap:lo=mid
  else:hi=mid
 return dict(threshold=lo,condition=float(s[0]/s[-1]),beta=x.tolist(),test=v,minimum=float(s[-1]))
t=np.arange(4097)/128
records={tag:channels(np.array([gaussian(tag,j,t[::16]) for j in range(3)])) for tag in tags}
records['mimic']=channels(shells('01034',t[::16])[0])
_,A,B=list(filters(t[::16]))[2]
out={}
for label,g in [('equal',[1,1]),('scaled',[.17,3.1]),('weak',[.001,1])]:
 rows={tag:tol(z,A,B,g) for tag,z in records.items() if tag!='00000'}
 print(label,'min',min((v['threshold'],k) for k,v in rows.items()),'cond',max(v['condition'] for v in rows.values()),'aff',rows[ref])
 out[label]=rows
Path('noise.json').write_text(json.dumps(out))
