from pathlib import Path
exec(Path('../../round592/comparison/score.py').read_text().split('rows=[]')[0])
old=list(csv.DictReader(open('../../round608/transfer/scores.csv')))
rows=[]
for fam in ['pure','mixed']:
 try:r,m=[dict(np.load(Path('abelian')/f'{fam}_{mode}_0.0_1000_1.0_0.025_70.npz')) for mode in ['rest','strong']]
 except FileNotFoundError:continue
 native=dict(np.load(Path('../../round599/refine/native')/f'{fam}_rest_0.0_1000_1.0_0.025_70.npz'))
 for start in [200,400]:
  for track in ('peak','centroid'):
   t=np.arange(start,951)
   a,b,c=[sample(d,track,t) for d in (r,m,native)]
   err=100*(b['freq']/a['freq']/np.sqrt(1-b['v']**2)-1)
   coarse=next(float(row['errPct']) for row in old if (row['family'],row['law'],row['mode'],row['start'],row['track'])==(fam,'abelian','strong',str(start),track))
   row=dict(family=fam,start=start,track=track,shiftPPM=1e6*(a['freq']/c['freq']-1),coarsePct=coarse,finePct=err,change=err-coarse,valid=abs(err-coarse)<.05 and abs(err)<.2,**b)
   print(*row.values());rows.append(row)
if rows:
 with open('scores.csv','w') as f:
  w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
