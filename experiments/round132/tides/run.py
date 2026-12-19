from acquire import *
import math,cmath
from collections import Counter
e=2/(2+.04*(.2*math.log(84.79318771573914)-.8));f=2-e
c2=(e*e+f*f)/2*((1/e+1/f)/2)**2*(1+.20890894205034952)
v=array('d',Path('records.bin').read_bytes())
if sys.byteorder!='little':v.byteswap()
it=iter(v)
def measure(L,q,a,b,k,g,m,n):
 h=.4/n;t=2*n
 def values():
  K,G,U,F=[complex(next(it),next(it))for j in range(4)]
  E=K+G+U;P=K+G-U;Q=K-G-U
  return [E,P,E-P+2*Q,E-2*P+2*Q,F]
 slices=[values()for i in range(t+3)]
 def displacement(j):
  return -h*h/3*sum((1 if i in (0,t)else 2 if i%2==0 else 4)*(t-i)*slices[i][j]for i in range(t+1))
 def second(j):return sum(w*slices[t+i][j]for i,w in enumerate([-1,16,-30,16,-1],-2))/(12*h*h)
 E,P,R,A,F=slices[t]
 y=displacement(1);x=displacement(2);z=displacement(3)
 dy=(E-slices[0][0])/c2
 return dict(L=L,n=n,q=q,a=a,b=b,k=k,g=g,m=m,goal=(a*b*q-k)%5 if min(a,b)>=0 and g and m else None,values=[E,P,R,A,y,x,z],check=abs(dy-y),continuity=abs(second(0)+c2*P)/c2,rel=abs(dy-y)/max(abs(y),1e-30))
out=[measure(L,q,*j)for L,q,js in groups()for j in js]
assert list(it)==[]
def read(z,s):return 3*round(5*cmath.phase(z*z)/math.tau)%5 if abs(z)>s else None
for l,name in enumerate(['space','transverse','long','difference','dy','dx','dx-dy']):
 live=[x for x in out if x['L']==20 and x['goal']!=None and x['k']==0]
 null=[x for x in out if x['L']==20 and x['goal']==None]
 def count(s):return Counter('blank' if read(x['values'][l],s)==None else 'ok' if read(x['values'][l],s)==x['goal'] else 'wrong' for x in live)
 print(name,count(1e-12),count(1e-10),'min',min(abs(x['values'][l])for x in live),'null',len(null),max(abs(x['values'][l])for x in null),'offset',sum(read(x['values'][l],1e-12)==x['goal'] for x in out if x['k']))
for L,n in [(20,32),(40,32),(80,32),(80,64),(160,64)]:
 data=[x for x in out if x['L']==L and x['n']==n and x['q']==1 and x['k']==0 and x['a']==2 and x['goal']!=None]
 print(L,n,'max',*[max(x[k] for x in data) for k in ('check','rel','continuity')],min(abs(x['values'][4])for x in data))
Path('results.json').write_text(json.dumps(out,default=lambda z:[z.real,z.imag]))
