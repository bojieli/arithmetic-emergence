from decimal import Decimal as D,getcontext
from fractions import Fraction as Q
from pathlib import Path
import json
getcontext().prec=104
pi=D('3.1415926535897932384626433832795028841971693993751058209749445923078164062862089986280348253421170679821481')
def cos(z):
 t=a=D(1)
 for n in range(1,95):
  t*=-z*z/(2*n*(2*n-1));a+=t
 return a
c=D('.01')
U=[D(1)]
prior=D(1)
for t in range(100):
 x=U[-1];assert x*x>D('1e-100')
 U.append(D('1.96')*x-prior+D('.004')*x*(x*x).ln());prior=x
rows=[]
for p in range(3,52,2):
 m=p//2
 C=[cos(2*pi*min(i,p-i)/p) for i in range(p)]
 x=[D(1)]*p;old=[D(0)]*p
 d=[D(1)]+[D(0)]*(p-1);prev=[D(0)]*p
 err=D(0);magnitudes=[]
 for t in range(4*m+1):
  amp=sum(C[(m*k)%p]*x[k] for k in range(p))/p
  err=max(err,abs(amp-d[m]))
  if t<m:assert d[m]==0
  if t==m:assert Q(d[m])==Q(1,100)**m
  magnitudes.append(abs(D('.002')*d[m]/U[t]))
  coeff=[D('1.928')+D('.004')*(U[t]*U[t]).ln()+2*c*cc for cc in C]
  def tick(y,z):return [coeff[k]*y[k]+c*(y[k-1]+y[(k+1)%p])-z[k] for k in range(p)]
  x,old=tick(x,old),x
  d,prev=tick(d,prev),d
 assert err<D('1e-85')
 peak=max(magnitudes)
 rows.append(dict(p=p,m=m,earliest=float(magnitudes[m]),peak=float(peak),argmax=magnitudes.index(peak),error=float(err),u=float(U[m]),normalized_first_transfer=str(Q(1,100)**m)))
 if p in [3,5,7,11,17,25,31,41,51]:print(p,m,float(magnitudes[m]),float(peak),magnitudes.index(peak))
Path('results.json').write_text(json.dumps(rows,indent=1))
