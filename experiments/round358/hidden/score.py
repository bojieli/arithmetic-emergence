from hidden import *
import random,math
def checkdata(X):
 for u in X[:2]:
  z=sorted(u);g=[y-x for x,y in zip(z,z[1:])];i=g.index(max(g))
  if i not in (1,2):return False
  if i==1:z=[-v for v in z[::-1]]
  if z[1]-z[0]<=.75*(z[2]-z[0]) or z[4]-z[3]>=.2*(z[2]-z[0]):return False
 z=sorted(X[2])
 return max(y-x for x,y in zip(z,z[1:]))>.75*(z[4]-z[0])
def run():
 rng=random.Random(358);G={};check={};eq=0.
 for line in Path('raw.txt').read_text().splitlines():
  n,d,tag,amp,*v=line.split()
  d=int(d);A=float(amp);z=list(map(float,v));assert len(z)==15 and all(map(math.isfinite,z))
  y=[z[i:i+5] for i in (0,5,10)]
  r=.04*.20890894205034952/d**2
  if tag in ('01234','01001'):
   check[n,d,tag,A]=[sorted(u) for u in y]
   if A==0:
    pred=[0.,2.,2.,D(d,int(n)),D(d,int(n))] if tag=='01234' else [0.,1.,1.,D(d,int(n))+1,D(d,int(n))+1]
    err=max(abs(w-u*r**4) for w,u in zip(sorted(y[0]),pred))
    assert err<1.e-14
  if affine(tag):
   eq=max(eq,max((max(v)-sorted(v)[3])/r**4 for v in y[:2]))
  for noise in [0,1]:
   if noise:
    for i in range(3):
     g=rng.choice([-1,1])*rng.uniform(.1,3.);b=rng.uniform(-1,1)*100*r**4
     y[i]=[g*(w+rng.uniform(-.025,.025)*r**4)+b for w in y[i]]
     rng.shuffle(y[i])
   key=f'{n}/{noise}'
   rec=G.setdefault(key,[0,0,0]);rec[0]+=1
   hit=checkdata(y);truth=affine(tag)
   rec[1]+=int(truth and not hit);rec[2]+=int(hit and not truth)
 print(G,'maximum target upper gap / rho⁴',eq)
 for n in ('10','65'):
  for A in (0.,1.e-7,.001,.1):
   X=check[n,19,'01234',A];Y=check[n,16,'01001',A]
   r=.04*.20890894205034952/19**2
   xx=[]
   for x,y in zip(X[:2],Y[:2]):
    g=(x[-1]-x[0])/(y[-1]-y[0]);e=max(abs((a-x[0])-g*(b-y[0])) for a,b in zip(x,y))/r**4
    xx.append(e)
   print(n,A,'pair mismatch',xx)
   G[f'collision/{n}/{A}']=xx
 Path('score.json').write_text(json.dumps(G,indent=1))
if __name__=='__main__':run()
