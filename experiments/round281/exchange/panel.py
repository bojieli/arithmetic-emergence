import sys,cmath
from math import prod
sys.path.insert(0,'../../round268/scatter')
from aliases import *
delta=tau/5
def triangle(x):return prod(((1+2*cos(t)+2*cos(2*t))/5)**2 for t in x)
@lru_cache(None)
def at(r,n,x,y,target):
 e=1/n
 def val(w):return features(r,0,e,(x,y,w))[0]-target
 lo,hi=0,pi/5
 if val(lo)>1e-11 or val(hi)<-1e-11:raise ValueError('W root missing')
 for _ in range(56):
  t=(lo+hi)*.5
  if val(t)<0:lo=t
  else:hi=t
 return (x,y,t)
def box(a,b,l):
 p=[(0,0)]
 for dx,dy,d in [(1,0,a),(0,1,b),(-1,0,a),(0,-1,b)]:
  for _ in range(l*d):p.append((p[-1][0]+dx,p[-1][1]+dy))
 assert p[-1]==(0,0)
 return p[:-1]
@lru_cache(None)
def edge(r,n,p,q,extra):
 e=1/n
 k=plus(q,p,-1)
 u=mul(k,.5)
 axis=1 if abs(k[0])>1e-12 else 0
 g=[0.,0.,0.];g[axis]=extra
 i=plus(g,u);o=plus(g,u,-1)
 A,d,v,f,err=vertex((r,0),p,q,0,e)
 B,h,b,w,err2=vertex((0,0),i,o,0,e)
 den=-product(d,d)
 assert den>0 and abs(f-triangle(k))<1e-12
 c=contract(A[1],B[1])
 length=lambda M:hypot(*(x for a in M for x in a))
 z=c/(length(A[1])*length(B[1]))
 # Retain a signed relative scale to distinguish a small filter from an accidental numerator zero.
 return v,c/den,f*w,z,max(err,err2),hypot(*plus(d,h)),max(abs(d[0]),abs(h[0]))
def phase(x):return x/abs(x)
def score(r,n,P,extra):
 z=[edge(r,n,a,b,extra)for a,b in zip(P,P[1:]+P[:1])]
 a=prod(phase(v)*phase(c)for v,c,*_ in z)
 flat=prod(phase(c)for v,c,*_ in z)
 gauge=lambda p:exp(1j*(1.702*sin(p[0]+p[1])+3.1*p[2]))
 w=prod(phase(v*cc*gauge(p)*gauge(q).conjugate())for (v,cc,*_),p,q in zip(z,P,P[1:]+P[:1]))
 return dict(phase=cmath.phase(a),flat=flat,gauge=abs(a-w),smallest=min(abs(v*c*f) for v,_,f,c,*_ in z),max_filter=max(t[2]for t in z),
   min_filter=min(t[2]for t in z),min_overlap=min(abs(t[0]) for t in z),div=max(t[4]for t in z),match=max(t[5]for t in z),energy=max(t[6]for t in z),freq=-mode(r,0,1/n,P[0])[0]*n/.8)
def event(r,n,a,b,l,offset=(0,0)):
 target=features(r,0,1/n,(0,0,0))[0]+3.90*(1+K-K/n**2)
 P=[at(r,n,delta*(x+offset[0])/l,delta*(y+offset[1])/l,target)for x,y in box(a,b,l)]
 row=score(r,n,P,.13)
 expected=tau*(a*b*pow(r,-1,5)%5)/5
 return dict(r=r,n=n,a=a,b=b,l=l,error=abs(exp(1j*row['phase'])-exp(1j*expected)),**row)
def smooth(r,n):
 h=.2/n
 P=[(x*.3*h,y*.4*h,0.)for x,y in [(-1,-1),(1,-1),(1,1),(-1,1)]]
 return dict(r=r,n=n,**score(r,n,P,.2*h))
def primary():
 rows=[]
 for r in (1,-1,2,-2):
  for n in (1,4,16,64):
   for l in (1,3,5):
    for a in (1,2,3,4):
     for b in (1,2,3,4):
      try:rows.append(event(r,n,a,b,l))
      except ValueError:rows.append(dict(r=r,n=n,l=l,a=a,b=b,failed=True))
 Path('primary.json').write_text(json.dumps(rows,indent=1))
 for l in (1,3,5):
  z=[x for x in rows if x['l']==l and not x.get('failed')]
  print(l,len(z))
  if z:print([(k,max(x[k]for x in z))for k in ('error','energy','match','gauge','div','max_filter')],[(k,min(x[k]for x in z))for k in ('min_filter','smallest','min_overlap','flat')])
 rows=[smooth(r,n)for r in (1,-1,2,-2)for n in (1,2,4,8,16,32,64,128)]
 Path('smooth.json').write_text(json.dumps(rows,indent=1))
 for x in rows:
  if x['r']>0:print(x['r'],x['n'],x['phase'],x['phase']*x['n']**2)
if __name__=='__main__':primary()
