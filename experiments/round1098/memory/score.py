from pathlib import Path
import csv,numpy as np
from itertools import product
ref=8.307717377497502e-05
models=['native','dilation','abelian','generic']
def trials(name):
 t={}
 for line in Path(name+'.txt').read_text().splitlines():
  kind,d,b,*a=line.split()
  t.setdefault((kind,int(d),int(b)),[]).append(list(map(float,a)))
 return {k:np.array(v) for k,v in t.items()}
data={name:trials(name) for name in models}
assert all(len(v)==18 for v in data.values())
with open('scores.csv','w') as f:
 w=csv.writer(f)
 w.writerow('mode d b law E0_relative J0_relative E100_total E_total medJ q05J correct opposite erased correct01 correct50 sign relative'.split())
 for key in data['native']:
  n=data['native'][key];b=key[-1]
  for name in models:
   a=data[name][key]
   assert len(a)==401 and np.all(np.isfinite(a))
   L=b*a[300:,1]/ref
   write=b*a[0,1]/ref
   w.writerow([*key,name,a[0,4]/n[0,4],a[0,1]/n[0,1],*[np.median(a[300::10,i])/a[0,4] for i in [5,4]],np.median(L),np.quantile(L,.05),sum(L>.1),sum(L<-.1),sum(abs(L)<=.1),sum(L>.01),sum(L>.5),sum(L>0),sum(L>.1*write)])
for key in data['native']:
 if key[-1]!=1:continue
 print(key[:2])
 for name in models:
  a=np.array([data[name][key[:2]+(b,)] for b in [1,-1]])
  L=a[:,300:,1]*np.array([1,-1])[:,None]/ref
  E=np.median(a[:,300::10,5]/a[:,0:1,4],1)
  print(name,'min correct max wrong',min((L>.1).sum(1)),max((L<-.1).sum(1)),'med J, E100 ratio',*[f'{v:.6g}' for v in [*np.median(L,1),*E]])
