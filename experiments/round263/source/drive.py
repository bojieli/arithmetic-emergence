from math import sin,cos,pi,hypot,tau
from cmath import exp
from pathlib import Path
import json,sys
sys.path.insert(0,'../../round250/stress')
from core import features
cases=[x for x in json.load(open('physical.json')) if x]
assert len(cases)==12 and all(x['alias'] for x in cases)
def drive(t,u,N=2048):
 # unit transverse component, normalized rotating amplitude
 x=p=0;w=exp(-1j*t)
 for n in range(N):
  x,p=2*cos(t)*x-p+exp(1j*u*n),x
 gain=abs(x-w*p)/N
 d=(u-t)/2
 ideal=abs(sin(N*d)/sin(d))/N if abs(sin(d))>1e-10 else 1
 assert abs(gain-ideal)<1e-10
 return gain
def check(row):
 t=row['theta'];u=row['p'][0]+row['q'][0]
 assert abs(t-u-tau)<1e-11
 hits={}
 for L in [100,400,1600,6400,25600,102400,409600,1638400]:
  p,q=[[round(x*L/tau)*tau/L for x in row[k][1:]] for k in ['p','q']]
  f=lambda a:features(row['r'],0,row['e'],a)[1]
  z=features(0,0,row['e'],[x+y for x,y in zip(p,q)])[1]
  hits[L]=drive(z,-f(p)-f(q))
 return dict(key=[row['r'],row['e']],pole=drive(t,u),detuned=drive(t,u+.031),grid=hits)
a=[check(row) for row in cases]
print('div, mismatch, perturbed',max(x['div']for x in cases),max(abs(x['tt']-x['residue'])for x in cases),min(x['control']for x in cases))
print(min(x['pole']for x in a),max(x['detuned']for x in a))
for L in a[0]['grid']: print(L,min(x['grid'][L]for x in a),max(x['grid'][L]for x in a))
Path('drive.json').write_text(json.dumps(a,indent=1))
