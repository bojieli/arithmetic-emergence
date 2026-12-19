from run import *
from math import prod
def vertex(rb,a,b,m,e):
 p=mode(*rb,e,a);q=mul(mode(*rb,e,b),-1)
 # Every x scalar symbol is periodic under shifts of 2pi/5. Choose the unwrapped representative with total shift m.
 t=list(p);t[1]+=tau*m/5
 T,D,*_=kernel(*rb,e,t,q)
 u=plus(t,q)[1:]
 l,_,_=features(0,0,e,u)
 f=shape(l)[2]**2/(1+shape(l)[0])
 d5=[1+2*cos(x)+2*cos(2*x)for x in u]
 g=[1]+[sqrt(f/8*(K*e*e+(1+K-K*e*e)*x*x))for x in d5]
 d=[x*y for x,y in zip(D,g)]
 U=[[x/(g[i]*g[j])for j,x in enumerate(row)]for i,row in enumerate(T)]
 k2=dot(d[1:],d[1:])
 B=[[((k2 if i==j else 0)-d[i]*d[j])/4 if i*j else 0 for j in range(4)] for i in range(4)]
 V=[plus(row,v)for row,v in zip(U,B)]
 def error(A):return hypot(*(dot(row,d)for row in A))/(hypot(*d)*hypot(*(x for row in A for x in row)))
 if rb[0]:
  vec=lambda a:cell(rb[0],a[0],a[1])[1][rb[1]]
  weight=sum(x*y.conjugate()*exp(-1j*tau*m*i/5)for i,(x,y)in enumerate(zip(vec(a),vec(b))))
 else:weight=float(m==0)
 return (U,V),d,weight,prod((x/5)**2 for x in d5),max(error(U),error(V))
def event(row):
 a,b=row['a'],row['b'];e=1/row['n']
 P=pair(a,b,row['p'],(1,2,-1),row['v'],row['beta'])
 x,y,z,w=[mul(p[1:],.2*e/c)for p in P]
 mid=mul(plus(x,y),.5);rel=mul(plus(z,mid,-1),1+row['data']['adjust'])
 z=plus(mid,rel);w=plus(mid,rel,-1)
 sums=[0j]*4;worst=0;contributions=[]
 for m in (0,1,2,-2,-1):
  if m and not (a[0]*b[0]):continue
  A,d,t,f,i=vertex(a,x,z,m,e)
  B,k,u,g,j=vertex(b,y,w,-m,e)
  assert hypot(*plus(d,k))<1e-8 and -product(d,d)>0
  worst=max(worst,i,j)
  if not m: phase=(t*u).conjugate()/abs(t*u)
  factor=phase*t*u/(-product(d,d)*row['target'])
  amps=[factor*contract(A[j],B[j])*r for r in [1,f*g]for j in [0,1]]
  if m==0:
   for j in [0,1]:assert abs(amps[j]-1-row['data']['physical'][j])<1e-8
  sums=plus(sums,amps)
  contributions.append([m,amps[1].real,amps[1].imag])
 return dict(errors=[abs(x-1)for x in sums],real=[x.real for x in sums],imag=[x.imag for x in sums],div=worst,contributions=contributions)
def main():
 rows=json.loads(Path('results.json').read_text())
 out=[]
 for r in rows:
  t=event(r)
  out.append({**{k:v for k,v in r.items()if k!='data'},**t})
 Path('full.json').write_text(json.dumps(out,indent=1))
 for n in (8,32,128,512):
  z=[x for x in out if x['n']==n]
  assert len(z)==96
  print(n,'div',max(x['div']for x in z))
  for j in range(4):
   spread=max(abs(x['real'][j]-z[i-i%4]['real'][j])for i,x in enumerate(z))
   print(j,max(x['errors'][j]for x in z),spread,max(abs(x['imag'][j])for x in z))
if __name__=='__main__':main()
