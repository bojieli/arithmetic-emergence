"""Independent perturbation calculation in a time-periodic basis."""
from forecast import *
def inner(v,w):return sum(a.conjugate()*b for a,b in zip(v,w))
def product(M,v):return [sum(a*b for a,b in zip(row,v)) for row in M]
def linear(M,v):
 n=len(M)
 t=[a[:]+[b] for a,b in zip(M,v)]
 for i in range(n):
  j=max(range(i,n),key=lambda k:abs(t[k][i]))
  t[i],t[j]=t[j],t[i]
  w=t[i][i];assert abs(w)>1.e-12
  t[i]=[a/w for a in t[i]]
  for j in range(n):
   if j!=i:t[j]=[a-t[j][i]*b for a,b in zip(t[j],t[i])]
 return [a[-1] for a in t]
def independent(c):
 l=c['base']+lam(c['q']);w=c['frequency'];dt=.2
 r=c['r'];f=c['cell'];f=[a/sqrt(inner(f,f)) for a in f]
 z=8-c['base']/K
 m=[[(z-4-2*cos(tau*r*i/5))*(i==j)-(abs(i-j) in [1,4])+f[i]*f[j] for j in range(5)] for i in range(5)]
 first=[1j*h*(f[(i+1)%5]-f[i-1]) for i in range(5)]
 second=[-h*h*(f[(i+1)%5]+f[i-1]) for i in range(5)]
 dd=inner(f,second)+2*inner(first,linear(m,first))
 def temporal(p,sign,derivative=False):
  M=[]
  for n in range(4):
   row=[0j]*4
   if not derivative:row[n]=-(2+dt*dt*(fp(U[n])-p))
   for a in [-1,1]:
    v=n+a
    row[v%4]=cmath.exp(-1j*w*dt*a)*(sign if v<0 or v>3 else 1)*(-1j*a*dt if derivative else 1)
   M.append(row)
  return M
 neutral=temporal(l,1)
 side=temporal(C-l,-1)
 der=temporal(l,1,True)
 u=[1]+linear([row[1:] for row in neutral[1:]],[-row[0] for row in neutral[1:]])
 assert max(map(abs,product(neutral,u)))<1.e-11
 norm=inner(u,u).real
 den=inner(u,product(der,u))
 dx=-(dt*dt)*norm/den*(2-K*dd)
 eta=1+fp(A)/D
 g=[2*x/(1+eta) for x in [1,eta,eta,1]]
 a,b=linear([[C-fp(A)-D,D],[D,C-fp(B)-3*D]],[.1*g[0]**2/A,.1*g[1]**2/B])
 second=[.2*c/y-.1*(x/y)**2 for x,y,c in zip(g,U,[a,b,-b,-a])]
 mix=[.2*x/y*z for x,y,z in zip(g,U,u)]
 t=linear(side,[dt*dt*y for y in mix])
 direct=inner(u,[x*y for x,y in zip(u,second)])*dt*dt/den
 cross=inner(mix,t)*dt*dt/den
 beta=direct+cross
 assert abs(dx.imag)+abs(beta.imag)<1.e-12
 return dict(beta=beta.real,Dx=dx.real,direct=direct.real,cross=cross.real)
if __name__=='__main__':
 for c in settings()[:4]:
  a=independent(c)
  print(a,metrics(c['r'],c['q']))
