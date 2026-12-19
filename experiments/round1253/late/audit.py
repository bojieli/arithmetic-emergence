import numpy as np,csv
from pathlib import Path
z=list(csv.DictReader(open('scores.csv')))
for sign in ['0.02','-0.02']:
 t,x,y=np.loadtxt(f'errors0.25_{sign}.csv',delimiter=',').T
 for i,e in enumerate((x,y,y-x)):
  v=next(a for a in z if a['h']=='0.25' and a['method']=='positive' and a['b']==sign and int(a['m'])==i)
  start=960
  peak=0.
  for k in range(start,len(t)-64):
   rates=(e[k+64:]-e[k])*1e6/(t[k+64:]-t[k])
   peak=max(peak,np.max(abs(rates)))
  print(sign,i,peak,'post vs whole',v['peak'])
  assert peak<=abs(float(v['peak']))+.0001
for p in sorted(Path('data').glob('*.csv')):
 ref=np.genfromtxt(Path('../../round1251/stationary/data')/p.name,delimiter=',',names=True)
 data=np.genfromtxt(p,delimiter=',',names=True)
 gap=max(max(abs(ref[k]-data[k][:len(ref)])) for k in ['ar','ai','br','bi','dar','dai','dbr','dbi','inner'])
 print(p,gap);assert gap<1e-8
