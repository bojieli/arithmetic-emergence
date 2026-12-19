import csv
from pathlib import Path
rows=list(csv.DictReader(open('pairs.csv')))
grid=[('1.25','0.05'),('1.0','0.05'),('1.25','0.025')]
with open('grid.md','w') as f:
 print('# R1092 • Resolution checks\n',file=f)
 print('Each entry gives the whole-window timing residual in ppm and the smaller retained energy fraction of the two trajectories. The nominal spatial and temporal spacings are 1.25 and .05. Finer space uses 1 and .05. Finer time uses 1.25 and .025. A and C controls were planned with the original runs, with no finer-time C requested. The D refinement was [registered separately](refinement.md) after seeing base-grid outcomes.\n',file=f)
 print('|Pair|Base|Finer space|Finer time|\n|---|---:|---:|---:|',file=f)
 for c in 'ACD':
  for lab in ['pure','mixed','weak']:
   s=[]
   for h,dt in grid:
    if c=='C' and dt=='0.025':s.append('—');continue
    q=[r for r in rows if (r['case'],r['family'],r['h'],r['dt'])==(c,lab,h,dt)]
    if not q:
     s.append('—' if c=='C' else 'pending')
     continue
    r=q[0];s.append(f"{float(r['ppm']):+.2f} / {float(r['loc_min']):.5f}")
   print('|'+lab[0].upper()+c+'|'+'|'.join(s)+'|',file=f)
 print('\nThe 5% amplitude criterion remains required for timing. Both MC and PC miss this criterion at both tested resolutions. No continuum convergence order follows from just one refinement of each step. [Full table](pairs.csv) · [Automated checks](verified.txt)',file=f)
