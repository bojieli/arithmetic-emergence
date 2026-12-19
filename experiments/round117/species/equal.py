"""High precision transfer for a charged and neutral equal-mass pair."""
from decimal import Decimal as D,getcontext
from pathlib import Path
import json
getcontext().prec=64
def root(f,a,b):
 a,b=D(a),D(b)
 assert f(a)<0<f(b)
 for _ in range(210):
  m=(a+b)/2
  if f(m)>0:b=m
  else:a=m
 return (a+b)/2
tau=D('.04')
g0=D('.001')
r=root(lambda t:t+2-1/t+t.ln()/125,'.41','.42')
eta=root(lambda t:t-1/t+r.ln()/125,'1','1.1')
C=(eta-r)/tau-D('.2')
k0=C/12-1
A=(5*(1+C+(r-1)/tau)).exp()
B=r*A
ga=2/(1+eta)
gb=eta*ga
ell=(5-D(5).sqrt())/2
def fp(x):return abs(x).ln()/5-D('.8')
def trace(l):
 x,y=1+eta-tau*l,1+1/eta-tau*l
 return 2+(x*y)**2-(x+y)**2
def omega(t):
 x=((2-t)/(2+t)).sqrt()
 assert x<D('.5')
 total=0
 y=x
 for i in range(160):
  total+=y/(2*i+1)
  y*= -x*x
  if abs(y)<D('1e-65'):break
 return 2*total/D('.8')
def R(l):
 x,y=1+eta-tau*l,1+1/eta-tau*l
 m=tau*(x*y*(ga*y+gb*x)-2*(x+y))
 t=trace(l)
 if l==0:return m/(tau*(x+y)*(x*y-2))
 return 2*l*m/(D('.8')*omega(t)*(1-t**2/4).sqrt())
def paired(l,phi,g):
 mat=[[D(int(i==j)) for i in range(4)] for j in range(4)]
 for u,m in [(A,ga),(B,gb),(-B,gb),(-A,ga)]:
  s=phi*m
  x,y=fp(u+s),fp(u-s)
  a,b=(x+y)/2,(x-y)/2
  f=1-2*g*s/(1+s*s).sqrt()
  mat=[[(2+tau*(a-f*l))*u+tau*b*v-p,u,(2+tau*(a-f*(C-l)))*v+tau*b*u-w,v] for u,p,v,w in mat]
 mat=[[u,p,-v,-w] for u,p,v,w in mat]
 m=sum(mat[i][i] for i in range(4))/2
 d=((sum(mat[i][j]*mat[j][i] for i in range(4) for j in range(4))+4)/2-m*m).sqrt()
 return omega(min([m+d,m-d],key=lambda t:abs(t-trace(l))))
def test(e):
 l=k0*e*e*ell
 predict=R(l)
 w=omega(trace(l))
 def response(phi,g):return (paired(l,-phi,g)-paired(l,phi,g))/(2*phi*g0*w)
 p=e*e*D('1e-5')
 full,half,neutral=response(p,g0),response(p/2,g0),response(p,D(0))
 assert neutral==0
 return dict(e=float(e),l=float(l),mass=float(w/e),prediction=float(predict),neutral=float(neutral),charged=float(full),
             error=float(abs(full-predict)),half_error=float(abs(half-predict)),paired_sum=float(trace(l)+trace(C-l)))
if __name__=='__main__':
 cross=root(lambda x:-trace(x)-trace(C-x),0,'.01')
 rows=[test(D(2)**-j) for j in range(13)]
 print('k0,cross,e,R0',k0,cross,(cross/k0/ell).sqrt(),R(D(0)))
 print(rows[0],rows[5],rows[-1])
 print('max error',max(r['error'] for r in rows),max(r['half_error'] for r in rows))
 Path('equal.json').write_text(json.dumps(dict(k0=str(k0),C=str(C),cross=str(cross),epsilon_cross=str((cross/k0/ell).sqrt()),R0=str(R(D(0))),rows=rows),indent=2)+'\n')
