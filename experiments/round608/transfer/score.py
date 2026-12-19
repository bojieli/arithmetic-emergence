from pathlib import Path
exec(Path('../../round592/comparison/score.py').read_text().split('rows=[]')[0])
rows=[]
for fam in ['mixed','pure','weak']:
 for law in ['native','abelian']:
  for mode in ['medium','kick','strong']:
   if law=='native':
    r=load(fam,'native','rest')
    if mode=='kick':m=load(fam,'native','kick')
   else:
    base=Path('../../round602/abelian')
    r=dict(np.load(base/f'{fam}_rest_0.0_1000_1.5_0.05_70.npz'))
    if mode=='kick':m=dict(np.load(base/f'{fam}_kick_0.0_1000_1.5_0.05_70.npz'))
   if mode!='kick':
    path=Path(law)/f'{fam}_{mode}_0.0_1000_1.5_0.05_70.npz'
    if not path.exists():continue
    m=dict(np.load(path))
   for start in [200,400]:
    for track in ('peak','centroid'):
     t=np.arange(start,951);a=sample(r,track,t);b=sample(m,track,t)
     pred=np.sqrt(1-b['v']**2);obs=b['freq']/a['freq']
     err=100*(obs/pred-1)
     row=dict(family=fam,law=law,mode=mode,start=start,track=track,errPct=err,slowdownErrPct=100*(obs-pred)/(1-pred),valid=min(a['minAmp'],b['minAmp'])>.5 and abs(err)<.2,**b)
     rows.append(row)
     if track=='peak' and start==200:print(fam,law,mode,*[round(row[k],6) for k in ('v','errPct','slowdownErrPct','minAmp')])
with open('scores.csv','w') as f:
 w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
