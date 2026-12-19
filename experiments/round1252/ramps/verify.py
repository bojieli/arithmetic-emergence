import csv, numpy as np
from pathlib import Path
from scipy.interpolate import PchipInterpolator
rows=list(csv.DictReader(open('scores.csv')))
for model in ['reduced','native']:
 for method in ['positive','raw']:
  for tag in ['all','post','tail']:
   z=[x for x in rows if (x['k'],x['method'],x['tag'])==(model,method,tag)]
   assert len(z)==36
   print(model,method,tag,min(float(x['peak']) for x in z),max(float(x['peak']) for x in z),sum(float(x['peak'])<=500 for x in z),sum(int(x['ok']) for x in z))
# independent check of every post-return peak, global time denominator = lab step after return
for r in rows:
 if r['tag']!='post': continue
 def load(stem):return np.load('data/'+stem+'.npz')['q']
 a=load('_'.join(r[k] for k in ['h','d','k','b']));ref=load(r['h']+'_0_'+r['k']+'_0')
 l,u=int(r['l'])*2,int(r['r'])*2+1
 errors=[]
 for k,m in zip('ab',[.4156269377774534,.3594356706798569]):
  def phase(x):
   z=x[k+'r']-1j*x[k+'i']
   if r['method']=='positive':z+=1j*(x['d'+k+'r']-1j*x['d'+k+'i'])/m
   return np.r_[0,np.cumsum(np.angle(z[:-1]*z[1:].conj()))]
  errors.append(PchipInterpolator(phase(ref),ref['t'])(phase(a)[l:u])-a['t'][l:u])
 i,j=np.triu_indices(u-l,k=64)
 for name,e in zip(['first','second','pair'],[*errors,errors[1]-errors[0]]):
  peak=max(abs(e[j]-e[i])*2e6/(j-i))
  assert abs(peak-float(r[name]))<.0001
print('144 post-return records independently verified')
