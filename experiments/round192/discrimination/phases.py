from decimal import Decimal as D,getcontext
from pathlib import Path
import json
getcontext().prec=55
h=D('.2');eps=1/D(16);K0=D('.20890894205034952')
K=K0*eps**2;H=1+K0-K;C=12*(1+K0);gamma=D('.032')
f0=D('-.8')+h*D('84.79318771573914').ln()
eta=1+h*h*f0;f1=(1/eta-1)/h**2
def law(x,k):
 if k<0:
  t=(2*x).exp()
  return (t-1)/(t+1)
 return x/(1+k*x*x).sqrt()
def angular(k,phi,p):
 def sym(j):
  x=(j*p*eps*h)**2
  s=t=x
  for z in range(2,12):
   t*=-x/(2*z*(2*z-1));s+=t
  return s
 L=K*sym(1)+H*sym(5)
 W=K*(4*sym(1)+sym(4))/5
 P2=(1-L/C)**2
 a,b,c,d=D(1),D(0),D(0),D(1)
 for f,q in zip([f0,f1,f1,f0],[1,eta,eta,1]):
  x=phi*q
  lam=L-2*gamma*law(x,k)*P2*W+5*eps**4*x**4*P2
  t=2+h*h*(f-lam)
  a,b,c,d=t*a-c,t*b-d,a,b
 z=2-(a+d);s=u=z
 for j in range(1,26):
  u*=z*j*j/(2*(j+1)*(2*j+1));s+=u
 return s.sqrt()/(4*h*eps)
def main():
 data={}
 null=D(str(json.loads(Path('forecast.json').read_text())['null']))
 for i in range(1,5):
  p=D(i)/10
  row={}
  for name,k in [('base',D(1)),('tanh',D(-1)),('null',null)]:
   def v(phi):return angular(k,phi,p)/p
   s=D('1e-12')
   row[name]=dict(v0=v(D(0)),weak=(v(s)-v(-s))/(2*s),finite=v(D('.001')))
  error=max(abs(a['weak']/row['base']['weak']-1) for a in row.values())
  print(i,row['base']['v0'],row['base']['weak'],error)
  data[str(p)]=dict(row=row,relative=error)
 Path('speeds.json').write_text(json.dumps(data,default=float,indent=1))
if __name__=='__main__':main()
