from analyze import *
from scan import nesting
def age(d,name):
 x=d[name]
 return np.r_[0,np.cumsum(np.sqrt(1-np.diff(x)**2))]
def calc(grid):
 a,b=[np.load('readings/'+grid+tag+'.npz') for tag in ('rest','wide')]
 paths=['nominal','direct','taper','hann20','hann40','hann64','trailing21','trailing101','causal']
 records=[];witness=[]
 for name in paths:
  n=7987 if name=='causal' else 8001
  p=phase(a[name+'q'])[:n];q=phase(b[name+'q'])[:n]
  t0=age(a,name)[:n];T=age(b,name)[:n]
  R=PchipInterpolator(p,t0,extrapolate=False)
  A=R(q)
  P=phase(a['nominalq']);Q=phase(b['nominalq'])
  nominal=PchipInterpolator(P,t)(Q)
  x=b[name];v=.5
  w1=nesting(p,q,t0,T,1000);w2=nesting(q,p,T,t0,1000)
  witness.append(dict(path=name,outer='rest' if w1>=w2 else 'moving',**dict(zip('bound a b i j outerage innerage left right'.split(),max(w1,w2)))))
  res=scan(A[2000:],T[2000:],1000)
  for k,l in [(2393,3548),(6562,7740)]:
   delta=lambda x:x[l]-x[k]
   norm=delta(t)*s
   poly=delta(T);inert=np.sqrt(delta(t)**2-delta(x)**2)
   phase_term=1e6*(delta(A)-delta(nominal))/poly
   path_term=1e6*(norm-inert)/poly
   var_term=1e6*(inert-poly)/poly
   base_term=1e6*(delta(nominal)-norm)/poly
   whole=1e6*(delta(A)/poly-1)
   assert abs(whole-(phase_term+path_term+var_term+base_term))<1e-6
   row=dict(path=name,k=k,l=l,age=poly,whole=whole,base=base_term,phase=phase_term,position=path_term,variance=var_term,early=x[k]-v*k,late=x[l]-v*l,late_worst=res['worst'],wi=res['i']+2000,wj=res['j']+2000,bound=witness[-1]['bound'])
   records.append(row)
   if k==6562:print(name,*(round(row[y],3) for y in ['whole','base','phase','position','variance','early','late','late_worst','bound']))
 save(grid+'-decomposition',records);save(grid+'-nesting',witness)
 for Z in range(-3,6):
  p=phase(a['fixed'][8+Z]);q=phase(b['fixed'][8+Z])-m*v*Z
  inv=PchipInterpolator(p,t)
  j=np.array([2393,3548,6562,7740])
  err=inv(q[j])-t[j]*s
  print('offset age errors',Z,np.round(err,4),np.round((err[3]-err[2])/(s*(7740-6562))*1e6,2))
if __name__=='__main__':
 for g in sys.argv[1:]:calc(g)
