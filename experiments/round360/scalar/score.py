from stable import score
from leading import *
from decimal import Decimal as D,getcontext,localcontext
from random import Random
getcontext().prec=64
def ratio(v):
 m=sum(v)/5
 q=[x-m for x in v]
 b=sum(x*x for x in q);a=sum(x**3 for x in q)
 assert b>0
 return 30*a*a/(b**3)
def main():
 rng=Random(360);rows={};extrema={}
 for line in Path('raw.txt').read_text().splitlines():
  n,d,t,A,*V=line.split()
  r=D('.04')*D('.20890894205034952')/D(d)**2
  v=list(map(D,V));assert len(v)==15
  for noise in (0,1):
   out={'dec64':[],'binary64':[],'round12':[],'round16':[],'stable':[]}
   for i in (0,5):
    x=v[i:i+5]
    if noise:
     b=D(str(rng.uniform(-1,1)))*r**2
     g=D(str(rng.uniform(.1,3)*rng.choice([-1,1])))
     x=[g*(w+r**4*D(str(rng.uniform(-.025,.025))))+b for w in x]
     rng.shuffle(x)
    f=ratio(x)
    out["stable"].append(score(list(map(float,x)),float(r)))
    for key,u in [('dec64',f),('binary64',D(ratio(list(map(float,x))))),('round12',round(f,12)),('round16',round(f,16))]:
     out[key].append(float((1-u)/(D('12.5')*r**4)))
   truth=affine(t)
   if truth:
    E=extrema.setdefault(d,[1,0]);E[0]=min(E[0],*out['dec64']);E[1]=max(E[1],*out['dec64'])
   for key,g in out.items():
    ok=all(.023<z<.04 for z in g)
    R=rows.setdefault((key,int(d),noise),[0,0,0,0])
    R[0]+=int(truth);R[1]+=int(not truth);R[2]+=int(truth and not ok);R[3]+=int(not truth and ok)
 print(extrema)
 for k in sorted(rows):print(*k,*rows[k])
if __name__=='__main__':main()
