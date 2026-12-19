"""Post-run ablation of the scalar uniform filter. No fit to 3D records."""
from timing import *
def finite(dist,g,bias=0.,sigma=3.,filtering=2):
 n=600;start=-5*dist//2;end=-start
 x=[(j-start+n//2)%n-n//2 for j in range(n)]
 def pulse(i):
  z=abs(i)*.2/sigma
  return exp(-z*z/2)*(1 if z<=2.5 else .5*(1+cos(2*pi*(z-2.5))) if z<3 else 0.)
 u=[pulse(i) for i in x];v=u[:]
 out=[]
 for t in range(301):
  out.append(u[end]/e[t%4])
  b=bias*e[t%4];b=b/sqrt(1+b*b)
  A=2*g*K*b
  J=[A*(2*u[j]-.8*(u[j-1]+u[(j+1)%n])-.2*(u[j-4]+u[(j+4)%n])) for j in range(n)]
  def lap(u,j):return K*(2*u[j]-u[j-1]-u[(j+1)%n])+2*u[j]-u[j-5]-u[(j+5)%n]
  if filtering>1:J=[J[j]-lap(J,j)/(12*(1+K)) for j in range(n)]
  u,v=[2*u[j]-v[j]+.04*(fp(t)*u[j]-lap(u,j)+J[j]-(lap(J,j)/(12*(1+K)) if filtering else 0.)) for j in range(n)],u
 return out
if __name__=='__main__':
 d=40
 out={}
 for filtered in (0,1,2):
  z=finite(d,.032,filtering=filtered)
  for sign in (-1,1):
   obs=timing(finite(d,.032,sign*.0001,filtering=filtered),z,d)
   print(filtered,sign,obs)
   out[f'{int(filtered)}/{sign}']=obs
 Path('finite.json').write_text(json.dumps(out,indent=1))
