from pathlib import Path
exec(Path('../../round592/comparison/score.py').read_text().split('rows=[]')[0])
targets=dict(mixed_uniform=-1809.72,pure_uniform=-2196.26,weak_uniform=-424.88,mixed_solo=-52774.91,pure_solo=-53889.23,weak_solo=-5688.31)
rows=[]
for name,pred in targets.items():
 fam=name.split('_')[0]
 try:r,m=[load(name,'0',mode) for mode in ('rest','kick')]
 except FileNotFoundError:continue
 for start in [200,400]:
  for track in ['peak','centroid']:
   t=np.arange(start,951)
   ref=sample(load(fam,'native','rest'),track,t)
   quench=sample(dict(np.load(Path('../../round602/abelian')/f'{fam}_rest_0.0_1000_1.5_0.05_70.npz')),track,t)
   a=sample(r,track,t);b=sample(m,track,t)
   shift=1e6*(a['freq']/ref['freq']-1)
   err=100*(b['freq']/a['freq']/np.sqrt(1-b['v']**2)-1)
   row=dict(name=name,start=start,track=track,shiftPPM=shift,staticPPM=pred,diffPPM=shift-pred,dilationPct=err,restScatter=a['logAmpStd'],scatterRatio=a['logAmpStd']/quench['logAmpStd'],minRest=a['minAmp'],**b)
   rows.append(row)
   if track=='peak':print(name,start,*[round(row[k],6) for k in ('shiftPPM','diffPPM','dilationPct','restScatter','scatterRatio','minRest','minAmp')])
if rows:
 with open('scores.csv','w') as f:
  w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
