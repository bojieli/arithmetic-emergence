from run import cases,profile
from itertools import combinations
from pathlib import Path
import json
import certify as iv
import contact as c
def analyze():
 prof={k:profile(k)[0] for k in cases()}
 out=[];checks=[]
 for b in range(1,5):
  for label in range(5):
   candidates=[(a,b,(a-label)*b%5) for a in range(5) if a or label==0]
   for u,v in combinations(candidates,2):
    t=1+min((min(15+j,20-j)+1)//2 for j in (u[0],v[0]))
    dif=[[x-y for x,y in zip(xx,yy)] for xx,yy in zip(prof[u],prof[v])]
    gap=[max(map(abs,row)) for row in dif]
    i=max(range(84),key=lambda j:abs(dif[t][j]))
    assert max(gap[:t])==0 and gap[t]>0
    out.append(dict(b=b,label=label,u=u,v=v,t=t,i=i,gap=gap))
 c.D=iv.Interval;c.h=iv.Interval('.04');c.p=iv.Interval('1.72')
 c.cos=iv.cos;c.tau=32*iv.arctan(5)-8*iv.arctan(239);c.F=iv.force
 for e in out:
  t,i=e['t'],e['i']
  z=c.join(*e['u'],t,i)-c.join(*e['v'],t,i)
  assert z.lo*z.hi>0
  assert abs(e['gap'][t]/abs(z.lo/iv.S)-1)<1e-11
  e.update(lower=z.lo,upper=z.hi)
 print('certified',len(out),'9/10',sum(r['t']==9 for r in out),sum(r['t']==10 for r in out))
 print('width',max(r['upper']-r['lower'] for r in out)/iv.S,'min',min(min(abs(r['lower']),abs(r['upper'])) for r in out)/iv.S)
 for T in [9,10,12,16,19,20,24]:
  values=[max(e['gap'][:T+1]) for e in out]
  print(T,min(values),max(values),*[sum(x>2*q for x in values) for q in [1e-15,1e-12,1e-10,1e-9,1e-8,1e-7]])
 Path('expanded.json').write_text(json.dumps(dict(denominator=iv.S,rows=out),indent=1))
if __name__=='__main__':analyze()
