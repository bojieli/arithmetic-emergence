from pathlib import Path
import numpy as np
from init import c
def row(name):
 p=Path(name+'.txt')
 a=np.loadtxt(p)
 m=np.loadtxt(name+'.log',usecols=(1,2,3,4,5))
 assert np.isfinite(a).all() and a.shape==(241,5) and np.array_equal(a[:,0],np.arange(241)) and m.shape==(2,5)
 v,w=np.polyfit(a[60:,0],a[60:,[1,4]],1)[0]
 return np.array([v/c,w,m[1,4]/m[0,4],m[1,3]/m[0,3],a[-1,1]-m[1,1]])
rows=[]
for tag in ['thin','2_.02','1_.02','2_.01']:
 try:
  a,b=[row(f'../../round744/moving/tour_{mode}_.04_1_240' if tag=='thin' else mode+'_'+tag) for mode in ['rest','boost']]
 except FileNotFoundError:continue
 err=b[1]/a[1]-np.sqrt(1-b[0]**2)
 print(tag,'beta w rms ball center_offset',b,'rest',a,'residual',err)
 rows.append(np.r_[err,b[2:4],a[2:4]])
if len(rows)==4:
 d=np.abs(rows-rows[1])
 print('absolute changes',d,'pass',np.all(d<[.0005,.02,.02,.02,.02]))
