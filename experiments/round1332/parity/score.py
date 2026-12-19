from pathlib import Path
import numpy as np,csv,sys
from probe import m1
from geometry import m0
pairs=np.loadtxt('carriers.txt').reshape(8,4,125)
rows=[]
for i in [0,1,2,3,4,5]:
 f=Path(f'case{i}.bin')
 if not f.exists() and '--partial' in sys.argv:f=f.with_suffix('.part')
 if not f.exists():continue
 a=np.fromfile(f,dtype='<f8',count=f.stat().st_size//136*17).reshape(-1,17)
 if len(a)<2:continue
 assert np.isfinite(a).all() and np.array_equal(a[:,0],np.arange(len(a))/2)
 if i in (0,3):
  ref=np.memmap(f'../../round1321/flux/case{i}.bin',dtype='<f8',mode='r',shape=(9601,383))[:len(a)]
  mismatch=max(abs(a[:,:8]-ref[:,:8]).max(),abs(a[:,9:13]-ref[:,8:133]@pairs[i].T/125).max(),abs(a[:,13:]-ref[:,133:258]@pairs[i].T/125).max())
  assert mismatch<1e-10
  print('control',i,mismatch)
 z=a[:,9:13:2]+1j*a[:,10:13:2]-1j*(a[:,13::2]+1j*a[:,14::2])/[m0,m1]
 phase=np.unwrap(np.angle(z),axis=0)
 change=abs(a[:,8]/a[0,8]-1)
 readable=bool((np.diff(phase,axis=0)>0).all() and (np.diff(phase,axis=0)<np.pi).all() and abs(z/z[0]).min()>.05)
 row=dict(case=i,end=a[-1,0],charge=change.max(),when=a[change.argmax(),0],retention=a[:,4].min()/a[0,2],loss=(a[0,3]-a[-1,3])/a[0,1],readable=readable,energy=abs(a[-1,1]/a[0,1]-1) if len(a)==9601 else None,pair=None,individual=None)
 if len(a)>=4801:
  r=(phase[4800:]-phase[2400:-2400])/(phase[2400]-phase[0])-1
  row.update(pair=abs(r[:,0]-r[:,1]).max()*1e6,individual=abs(r).max()*1e6)
 print(row)
 rows.append(row)
if rows:
 with open('partial.csv' if '--partial' in sys.argv else 'summary.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
print('complete',sum(x['end']==4800 for x in rows),'of 6')
