import numpy as np,glob,csv
from pathlib import Path
records=[]
for path in sorted(Path('traces').glob('*.npz')):
 fam,w,h,R,S,N,k,m,seed=path.stem.split('_')
 a=np.load(path)['y']
 t=a[:,0]
 n=np.sqrt(a[:,1]/a[0,1])
 core=np.sqrt(a[:,2]/a[0,2])
 z=np.sqrt(a[:,3]/a[0,1])
 half=len(t)//2
 vals=lambda q:np.polyfit(t[q],np.log(n[q]),1)[0]
 if seed=='0':
  if m=='1':continue
  b=np.load(str(path).replace('_0_0.npz','_1_0.npz'))['y']
  if k=='0' or fam=='vac':assert np.max(abs(b-a))/a[0,1]<1e-12
  z1=np.sqrt(b[:,3]/a[0,1])
  if S=='100' and R=='140':print(fam,w,k,'P,2P,4P',*[round(x,7) for pair in zip(z[[10,20,40]],z1[[10,20,40]]) for x in pair])
  row=dict(kind='neutral',family=fam,w=w,h=h,R=R,S=S,k=k,model='both',seed=seed,first=z[10],last=z[40],max=z.max(),second=z1[10],third=z1[40],fourth=z1.max())
 else:
  row=dict(kind='random',family=fam,w=w,h=h,R=R,S=S,k=k,model=m,seed=seed,first=n[-1],last=core[-1],max=max(n),second=vals(slice(0,half)),third=vals(slice(half,None)),fourth=max(core))
  if seed in ('2','3'):print('gain',fam,k,m,seed,S,'end %.6g max %.6g early/late %.6g %.6g'%(row['first'],row['max'],row['second'],row['third']))
 records.append(row)
for kind in ('neutral','random'):
 rows=[r for r in records if r['kind']==kind]
 if kind=='neutral':
  for r in rows:
   if r['family']=='mixed' and r['w']=='.394591845'.replace('.','0.') and r['k']=='1':print(r['S'],r['h'],r['first'],r['second'],r['last'],r['third'])
 else:
  sub=[r for r in rows if r['k']!='0']
  print('max W gain, min and max late slopes',max(r['max'] for r in sub),min(r['third'] for r in sub),max(r['third'] for r in sub))
 names=list(rows[0])[:-6]+('nativeP native4P nativeMax comparatorP comparator4P comparatorMax' if kind=='neutral' else 'gain coreGain peakGain earlySlope lateSlope peakCoreGain').split()
 with open(kind+'.csv','w') as f:
  w=csv.writer(f);w.writerow(names);w.writerows([r.values() for r in rows])
