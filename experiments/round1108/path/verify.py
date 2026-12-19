from pathlib import Path
import csv,numpy as np
from functools import lru_cache
from scipy.interpolate import PchipInterpolator
base=Path('../../round1103/moving/compact')
def table(name):return list(csv.DictReader(open(name+'.csv')))
@lru_cache(None)
def streams(src,tag,mode):
 d=np.load(base/(tag+'.npz'));b=d['params'][-1]
 if mode=='observed':
  a=np.load('raw/'+tag+'.npz');q=a['q'];z=a['z']
 else:
  a=np.load(('delayed/' if src=='fixed' else 'acquired/')+tag+'.npz');q=a[mode+'q'];z=a[mode]
 p=-b*np.unwrap(np.angle(q));p-=p[0]
 v=np.diff(z)
 assert max(abs(v))<1 and min(np.diff(p))>0 and max(p[12:]-p[:-12])<2*np.pi and min(abs(q[2000:]))>.05*abs(q[0])
 tau=np.r_[0,np.cumsum(np.sqrt(1-v*v))]
 return p,tau
n=0
for src,witness in [('results','witnesses'),('more','extra'),('fixed','fixedwitness')]:
 for a in table(witness):
  outer=a['outer'];inner=a['name'] if outer==a['rest'] else a['rest']
  p,s=streams(src,outer,a['mode']);q,t=streams(src,inner,a['mode'])
  i,j,k,l=[int(a[z]) for z in ['a','b','i','j']]
  A=s[j]-s[i];B=t[l]-t[k]
  assert p[i]<q[k] and q[l]<p[j] and min(i,k)>=2000 and min(A,B)>=int(a['gap'])-1e-8
  assert abs((B-A)/(B+A)*1e6-float(a['bound']))<1e-5
  n+=1
print('independently verified strict nesting and age differences',n)
n=0
for src in ['results','more','fixed']:
 for a in table(src):
  if a['mode']=='nominal':continue
  p,s=streams(src,a['rest'],a['mode']);q,t=streams(src,a['name'],a['mode'])
  r=PchipInterpolator(p,s)(q)
  # independently check the two claimed limiting slopes and all eligible pairs with prefix extrema
  gap=int(a['gap']);j=np.arange(2000,len(t));i=np.searchsorted(t,t[j]-gap,side='right')-1
  keep=i>=2000;j=j[keep];i=i[keep]
  assert sum(i-1999)==int(a['n'])
  for k,d in [('low',-1),('high',1)]:
   e=d*(r-(1+float(a[k])/1e6)*t)
   worst=np.max(e[j]-np.minimum.accumulate(e[2000:])[i-2000])
   assert abs(worst)<1e-7,(a,worst)
  n+=1
print('prefix extrema and counts independently verified',n)
for label in ['budget','slack','width','amp','increment','gap12']:
 xs=[float(r[label]) for r in table('fixedpaths')];print(label,min(xs),max(xs))
for r in table('fixed'):
 a=next(x for x in table('more') if x['mode']=='receiver' and x['name']==r['name'] and x['gap']==r['gap'])
 assert abs(float(r['worst'])-float(a['worst']))<.1
print('two-unit launch delay shifts worst rates by <0.1 ppm')
