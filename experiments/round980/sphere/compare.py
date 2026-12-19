import numpy as np,sys,os
from pathlib import Path
pred={q:np.loadtxt(tag+'.txt') for q,tag in zip('lmp',['weak','mixed','pure'])}
os.chdir('../../round957/volume')
sys.path.insert(0,'.')
from score import measure
a=[];b=[]
for law,e in [('low',.004),('high',.008)]:
 row=[]
 for q in 'lmp':
  if not Path(f'{law}_{q}200_.04_720_2.txt').exists():continue
  y=measure(law,q)/e
  row.append(y)
  print(law,q,y,'error',y[1:5]-pred[q])
  if (law,q)!=('low','p'):a.append(y[1:5]-pred[q]);b.append(y[1:5]-1)
 if len(row)==3:print('spread',np.ptp(row,axis=0))
if len(a)==5:
 r=lambda a:np.mean(np.square(a),axis=0)**.5
 print('point RMS',r(b),'prediction RMS',r(a),'pass',r(a)[0]<.001)
