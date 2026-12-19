import json
from math import exp,fsum,log,sin,pi,erfc,sqrt
from itertools import combinations
from decimal import Decimal
short={(w,h,r):list(map(Decimal,u)) for w,h,r,*u in json.load(open("short.json"))}
data={}
for line in open('echoes.txt'):
 W,k,h,r,*u=map(float,line.split())
 data[int(W),int(k),int(h),int(r)]=u
orders=sorted({r for W,k,h,r in data})
def select(widths,weak=1,half=0):
 return [(w,r,data[w,weak,half,r]) for w in widths for r in orders]
def d(u,v,T):return max(abs(a-b) for a,b in zip(u[:T+1],v[:T+1]))
def margin(entries,T,name):
 if T<=12 and name!='fifth-only':
  entries=[(w,r,short[w,int(name=='half'),r]) for w,r,u in entries]
 if name=='fifth-only':
  # In the fifth-only graph r and 5r have the same reachable component.
  entries=[(w,r,data[w,0,0,r//5 if r%5==0 else r]) for w,r,u in entries]
 pairs=[(float(d(u,v,T))/2,w,r,z,p) for (w,r,u),(z,p,v) in combinations(entries,2) if r!=p]
 best={r:min(row[0] for row in pairs if r in (row[2],row[4])) for r in orders}
 return min(pairs),[sum(x>err for x in best.values()) for err in (1e-12,1e-9,1e-7,1e-5)],best
def confuse(entries,T):
 good=[]
 for w,r,u in entries:
  best=min((d(u,v,T),s) for _,s,v in select([60]))
  if best[1]==r:good.append(r)
 return len(good)
def score():
 result={}
 for name,entries in [('standard',select([60])),('half',select([60],half=1)),('unknown-size',select([40,60,80])),('fifth-only',select([60],0))]:
  result[name]={}
  print(name)
  for T in (4,8,12,20,40,70,140,240,512):
   closest,counts,allm=margin(entries,T,name)
   result[name][T]=[closest,counts,allm]
   print(T,*(f'{x:.4g}' if isinstance(x,float) else x for x in closest),*counts)
 mismatch=max(d(data[60,0,0,r],data[60,0,0,r*5],512) for r in orders if r%5)
 assert mismatch<1e-12
 print('fifth-only maximum mismatch',mismatch)
 print('T, correct fixed-60 full-kick templates applied to W40, W80, half-kick')
 for T in (20,70,140,512):
  print(T,confuse(select([40]),T),confuse(select([80]),T),confuse(select([60],half=1),T))
 with open('margins.json','w') as out:json.dump(result,out,indent=1)
def filtered():
 g=1+.04*(.2*log(84.79318771573914)-.8)
 a=.64*((1+1/g)/2)**2*(1+g*g)/2
 k0=.20890894205034952;k=k0/64;J=1+k0-k
 t=65536;N=3840;V=60**3
 weights=[(2 if j else 1)*exp(-a*j*j/(4*t)) for j in range(N+1)]
 gap=min(.5*k*sin(pi/5)**2,.5*J*sin(pi/12)**2,4*k*sin(pi/5)**2,4*J*sin(pi/12)**2)
 x=.04*gap;S=g+1/g;A=1+g-x;B=1+1/g-x
 floor=x*(S-x)*(A*B+A+B)
 err=exp(-t*floor/a)+4*sqrt(pi*t/a)*erfc(N*sqrt(a/(4*t)))/sum(weights)
 print('gap, angle² floor, filter bound',gap,floor,err)
 print('order filtered true absolute discrepancy inferred order with W=60/40/80')
 samples=[]
 for W,r,u in select([60]):
  z=fsum(w*((u[4*j]+u[4*j-1])/2 if j else 1) for j,w in enumerate(weights))/fsum(weights)
  gap=abs(z-1/(V*r));samples.append(gap)
  def choose(n):return min(orders,key=lambda o:abs(1/(n*3600*o)-z))
  print(r,z,1/(V*r),gap,*(choose(n) for n in (60,40,80)))
  assert choose(60)==r
 print('max residual',max(samples),'noise budget',1/(120*V)-err)
if __name__=='__main__':score();filtered()
