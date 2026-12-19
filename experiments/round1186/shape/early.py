from projection import *
import sys
Z=np.arange(-128,129)
labels={1174:'phase',1182:'rate',1185:'matched',1187:'rate'}
def calc(K,key,n):
 k,r,o,p,b,a=modes(K,key,n)
 t=g*(np.array([200,320,480])[:,None]+v*Z);z=g*(Z+v*np.array([200,320,480])[:,None])
 prefactor=.5*A*(np.exp(1j*np.pi/7) if K==2 else 1.)
 def wave(sign):
  c=a*j0(10*r)*(b if sign==1 else 1-b)
  # Evaluate on tilted slice via successive frequency and momentum factors
  E=g*(sign*o-v*k[:,None]);P=g*(k[:,None]-v*sign*o)
  ages=np.array([200,320,480])
  w=np.exp(1j*Z[:,None]*P.ravel())
  return prefactor*((c.ravel()*np.exp(-1j*ages[:,None]*E.ravel()))@w.T)
 return wave(1),wave(-1)
def estimate(q):
 a=abs(q)/(.5*A)
 use=abs(Z)<=10
 c,b,l=np.polyfit(Z[use],np.log(a[use]),2)
 return dict(center=np.sum(Z*a*a)/np.sum(a*a),width=1/np.sqrt(-2*c) if c<0 else np.nan,peak=np.exp(l-b*b/(4*c)) if c<0 else np.nan,axis=a[128])
def run(r,K):
 key=labels[r]
 f,b=calc(K,key,48);f2,b2=calc(K,key,80)
 if r==1187:f,b,f2,b2=[x/np.sqrt(g) for x in (f,b,f2,b2)]
 D=np.load(f'{r}-{K}.npz')
 q=D['q4']
 rows=[]
 for n,age in enumerate([200,320,480]):
  def err(u):return np.max(abs(u[n]))/(.5*A)
  row=dict(round=r,K=K,age=age,interp=err(q-D['q6']),convergence=err(f+b-f2-b2),linear_gap=err(q-f2-b2),back_max=err(b2),back_center=abs(b2[n,128])/(.5*A))
  for label,z in [('data',q),('linear',f2+b2),('forward',f2)]:
   row.update({label+'_'+name:value for name,value in estimate(z[n]).items()})
  print(r,K,age,*[round(float(v),6) for v in row.values()][3:])
  rows.append(row)
 write(f'early-{r}-{K}',rows)
if __name__=='__main__':run(*map(int,sys.argv[1:]))
