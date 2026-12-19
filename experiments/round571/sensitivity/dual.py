import csv,numpy as np
from freeze import *
rows=list(csv.DictReader(open('scores.csv')))
for t in [200,400]:
 for track in ['peak','centroid']:
  fix=next(float(s.split()[-1])*1e-6/2 for s in open('common.txt') if s.startswith(f'mixed {t} {track} '))
  for label in ['R557','R567']:
   sub=[r for r in rows if int(r['start'])==t and r['track']==track and r['label']==label]
   shifts=[]
   for x in sub:
    v,a,b=[float(x[key]) for key in ['v','c0','cc']]
    observed=np.log1p(float(x['paired'])*1e-6)
    model=np.log1p(float(x['model'])*1e-6)
    shifts.append([a*b,observed,model,model+fix*np.sign(a*b-1)])
   lo,hi=sorted(shifts)
   print(t,track,label,'half obs/model/add common (ppm)',*[round(z,4) for z in (np.array(hi[1:])-np.array(lo[1:]))*5e5])
