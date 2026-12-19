from design import *
gamma=.001
eta=1+fp(A)/D
g=[2/(1+eta),2*eta/(1+eta)]
G=g+g[::-1]
def coupled(l,phi,k):
 def step(u,p,v,w):
  for f0,t in zip(U,G):
   a,b=fp(f0+phi*t),fp(f0-phi*t)
   a,b=(a+b)*.5,(a-b)*.5
   f=1-2*k*phi*t
   u,p,v,w=(2+.04*(a-f*l))*u-p+.04*b*v,u,(2+.04*(a-f*(C-l)))*v-w+.04*b*u,v
  return u,p,-v,-w
 m=[step(*[int(i==j) for i in range(4)]) for j in range(4)]
 tr=sum(m[j][j] for j in range(4))
 tr2=sum(m[i][j]*m[j][i] for i in range(4) for j in range(4))
 y=tr*.5
 z=sqrt(.5*(tr2+4)-y*y)
 x=min([(y+z)*.5,(y-z)*.5],key=lambda x:abs(x-cos(angle(l))))
 return acos(x)/.8
def slope(l):
 def deriv(u,v):
  a=b=0
  for t,c in zip(G,U):
   z=2+.04*(fp(c)-l)
   u,v,a,b=z*u-v,u,z*a-b+.08*gamma*l*t*u,a
  return a,b
 return -(deriv(1,0)[0]+deriv(0,1)[1])/(1.6*sin(angle(l)))
def xy(r,p):
 a=[1.+0j]*5
 for _ in range(180):
  b=[(4+2*cos(tau*r*i/5))*a[i]+cmath.exp(1j*p*h)*a[(i+1)%5]+cmath.exp(-1j*p*h)*a[(i-1)%5] for i in range(5)]
  z=sqrt(sum(abs(t)**2 for t in b))
  a=[t/z for t in b]
 return K*(8-z)+4*sin(p*.5)**2
def case(r,branch,v):
 lo,hi=(0.,.18) if branch=='L' else (.2,.65)
 for _ in range(36):
  q=(lo+hi)/2
  if (design(r,q)['speed']<v)==(branch=='L'):lo=q
  else:hi=q
 if v==0:q=0.
 d=design(r,q)
 assert abs(d['speed']-v)<1e-6
 l=d['base']+lam(q)
 shift=slope(l)
 diff=lambda e,k:(coupled(l,e,k)-coupled(l,-e,k))/(2*e)
 def curvature(dp):return 2*(angle(xy(r,dp)+lam(q))-angle(xy(r,0)+lam(q)))/(.8*dp*dp)
 hess=(4*curvature(.001)-curvature(.002))/3
 z=dict(r=r,v=v,branch=branch,q=q,l=l,w=d['frequency'],moving=d['moving'],shift=shift,full=diff(.02,gamma),half=diff(.01,gamma),zero=diff(.02,0),clock=-shift/(gamma*d['frequency']),acc=-hess*shift/gamma)
 print(r,v,branch,*[round(z[k],6) for k in ('q','clock','acc','moving')],format(abs(z['full']/shift-1),'.2g'))
 return z
if __name__=='__main__':
 rows=[case(r,b,v) for r in [1,2] for b in 'LH' for v in [0,.125,.25,.5,.68] if v or b=='L']
 for b in 'LH':
  group=[d for d in rows if d['branch']==b]
  for k in ['clock','acc']:
   print(b,k,[sum(abs(d[k]-1)<tol for d in group) for tol in [.01,.05]])
 print('max',max(abs(d[k]/d['shift']-1) for d in rows for k in ['full','half']))
 Path('results.json').write_text(json.dumps(rows,indent=1))
