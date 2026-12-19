import numpy as np,csv,sys
from pathlib import Path
sys.path.insert(0,'../../round1319/feedback')
from series import W,pairs,freq,m
rows=[]
case=3
for s,i in [(1,4),(1.125,3),(1.125,2),(1,3),(1,2),(1.125,4)]:
 p=Path('../../round1321/flux/case3.bin') if (s,i)==(1,4) else Path(f'run{s}_{i}.bin')
 freq0=np.loadtxt(f'../../round1307/partition/params{i}.txt')[:2]
 freq=np.sqrt(m*m-(m*m-freq0*freq0)/s**2)
 if not p.exists() and '--partial' in sys.argv:p=p.with_suffix('.part')
 if not p.exists():continue
 a=np.fromfile(p,dtype='<f8',count=p.stat().st_size//(383*8)*383).reshape(-1,383)
 n=len(a)
 if n<961:continue
 assert np.isfinite(a).all() and np.all(a[:,0]==np.arange(n)/2)
 u=a[:,8:133]@pairs[case].T/125
 v=a[:,133:258]@pairs[case].T/125
 z=u[:,::2]+1j*u[:,1::2]-1j*(v[:,::2]+1j*v[:,1::2])/m
 phase=np.unwrap(np.angle(z),axis=0)
 core=a[:,3];E=a[0,1]
 lost=(core[0]-core)/E
 half=lost+.5*(a[0,7]-a[:,7])/E
 current=np.cumsum(a[:-1,5:7]+a[1:,5:7],axis=0)*.25/E
 closure=np.abs(np.column_stack((lost,half))[1:]-current)
 print('scale,index',s,i,'last',a[-1,0],'closure',closure.max(axis=0),'flag',closure.max()>1e-4,'end energy',abs(a[-1,1]/E-1) if n==9601 else None)
 for t in [480,1200,2400,4800]:
  j=t*2
  if n<=j:continue
  waves=a[:j,258:]@W.conj()/125
  win=np.hanning(j)
  spec=np.fft.fft(waves*win[:,None],axis=0)
  mask=abs(abs(2*np.pi*np.fft.fftfreq(j,.5))-sum(freq))<.02
  power=(abs(spec[mask])**2).sum()/(j*(win@win))
  steps=np.diff(phase[:j+1],axis=0)
  ok=bool(steps.min()>0 and steps.max()<np.pi and (abs(z[:j+1])/abs(z[0])).min()>.05)
  row=dict(scale=s,ratio={2:.5,3:.75,4:1}[i],t=t,loss=lost[j],half_loss=half[j],flux=current[j-1,0],half_flux=current[j-1,1],peak_closure=closure[:j].max(),min_retention=a[:j+1,4].min()/a[0,2],power=power,readable=ok)
  if t>=2400:
   delta=(phase[4800:j+1]-phase[2400:j-2399])/(phase[2400]-phase[0])-1
   row.update(pair_ppm=abs(delta[:,0]-delta[:,1]).max()*1e6,individual_ppm=abs(delta).max()*1e6)
  print(t,*(round(float(row[k]),9) for k in ['loss','min_retention','power']),ok,row.get('pair_ppm'),row.get('individual_ppm'))
  rows.append(row)
if rows:
 with open('partial.csv' if '--partial' in sys.argv else 'summary.csv','w') as f:
  w=csv.DictWriter(f,[*list(rows[0]),'pair_ppm','individual_ppm']);w.writeheader();w.writerows(rows)
print('complete',sum(x['t']==4800 for x in rows),'of 6')
