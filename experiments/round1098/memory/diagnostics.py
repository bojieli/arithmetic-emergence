import numpy as np, csv
from pathlib import Path
M={}
for name in ['native','dilation','abelian','generic']:
 with open(name+'.bin','rb') as f:
  K=np.fromfile(f,'d',15625).reshape(125,125)
  A,m=np.fromfile(f,'d',2)
  F=np.fromfile(f,'d',750).reshape(6,125)
  Y=F[0]+1j*F[1]
 print(name,'diag spread, row sums, k=2 eigen residual, fourth moment, mean quadratic and RMS, mean cubic, spread of mean square')
 u=Y.real; quad=u*(K@u)+K@(u*u)/2;cubic=u*(K@(u*u))/2
 print(*['%.9g'%v for v in [np.ptp(np.diag(K)),max(abs(K.sum(0))),max(abs(K@Y-m*m*Y)),np.mean(abs(Y)**4),quad.mean(),np.mean(quad**2)**.5,cubic.mean(),np.std(abs(Y)**2)]])
 M[name]=K
if not Path('scores.csv').exists():exit()
d=list(csv.DictReader(open('scores.csv')))
for a in ['J0_relative','E0_relative']:
 print(a,max(abs(float(r[a])-1) for r in d))
for key in ['correct01','correct50','sign','relative']:
 print('min correct/101 by launch and model',key)
 for mode,dim in sorted({(r['mode'],r['d']) for r in d}):
  print(mode,dim,*[min(int(r[key]) for r in d if (mode,dim,name)==(r['mode'],r['d'],r['law'])) for name in M])
a={}
for path in Path('../../round1091/memory/fine').glob('lane?.txt'):
 for line in path.read_text().splitlines():
  s,d,b,*r=line.split()
  if (s,d) not in [('peak','3'),('rms','4')]:continue
  a.setdefault((s,d,b),[]).append(list(map(float,r)))
for (s,d,b),arr in a.items():
 z=[]
 for line in Path('native.txt').read_text().splitlines():
  mode,k,j,*r=line.split()
  if k==d and j==b and mode in ['fine','rmsfine']:z.append(list(map(float,r)))
 delta=np.abs(np.array(z)-np.array(arr))
 print('archive',s,d,b,'max drift J/ref E/E0',delta[:,1].max()/8.307717377497502e-05,delta[:,4:].max()/arr[0][4])
