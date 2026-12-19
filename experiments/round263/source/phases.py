"""Retrospective projection on the four sampled phases of a Floquet wave."""
import sys;sys.path.insert(0,"../../round250/stress")
from pathlib import Path
from cmath import exp
import json
from core import *
def factors(l):
 t=shape(l)[1]
 a,b,c,d=clock(l,0)
 x,p=1,(exp(-1j*t)-a)/b
 out=[]
 for j in range(4):
  out.append(x*norm(l,j)/norm(l))
  x,p=(G[j]-.04*l)*x-p,x
 assert abs(x-exp(-1j*t))<1e-11 and max(abs(abs(z)-1) for z in out)<1e-10
 return out
def score(x):
 lam=lambda p:features(x['r'],0,x['e'],p[1:])[0]
 a,b=factors(lam(x['p'])),factors(lam(x['q']))
 vals=[abs(sum(a[j]*b[j]*exp(-1j*j*(x['theta']-tau*k)/4) for j in range(4)))/4 for k in range(4)]
 assert abs(sum(z*z for z in vals)-1)<1e-10
 return vals
rows=[score(x) for x in json.loads(Path('physical.json').read_text()) if x]
print(min(x[0]for x in rows),max(x[0]for x in rows),min(x[1]for x in rows))
Path('phases.json').write_text(json.dumps(rows,indent=1))
