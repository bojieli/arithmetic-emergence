import csv,numpy as np
from pathlib import Path
ref={(r['family'],int(r['start'])):float(r['restShiftPPM']) for r in csv.DictReader(open('../../round602/abelian/scores.csv')) if r['tag']=='0' and r['track']=='peak'}
for f in ['mixed','pure','weak']:
 for m in ['mapped','uniform','solo']:
  w0=float(np.load('../../round494/moving/'+f+'.npz')['w'])
  for T,R in [(1000,750),(6000,400)]:
   p=Path(f'{f}_{m}_{T}_1_0.05_{R}.npz')
   if not p.exists():continue
   d=np.load(p)
   arm='uniform' if m=='mapped' else m
   w1=float(np.load(f+'_'+arm+'.npz')['w'])
   refd=np.load(f'../../round594/static/{f}_native_1.0_0.05_{R}_{1000 if R==750 else 6500}.npz')
   slope=lambda x:abs(np.polyfit(t,x['phase'][t],1)[0])
   for l,h in ([(200,950),(400,950)] if T==1000 else [(1000,3000),(3000,5900)]):
    t=np.arange(l,h+1)
    y=1e6*(slope(d)/slope(refd)-1)
    de=y-ref[f,l] if m=='mapped' and T==1000 else y-1e6*(w1/w0-1)
    print(f,m,l,h,'ppm %.5f delta %.5f std %.6f amp %.5f %.5f share %.5f %.5f'%(y,de,np.std(np.log(d['amp'][t])),d['amp'][t].min()/d['amp'][0],d['amp'][t].max()/d['amp'][0],d['share'][0].max(),d['share'][t].max()))
