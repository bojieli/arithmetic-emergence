from identify import *
from pathlib import Path
import csv,numpy as np
models={D:model(path) for D,path in paths.items()}
raw=np.load('blind.npz')['raw']
with open('ties.csv','w') as f:
 c=csv.writer(f);c.writerow('mode case candidate rank sample_count residual exact_fit_underdetermined'.split())
 for mode in ['snapshot','average']:
    for i,x in enumerate(np.moveaxis(raw,-1,0)):
        for D,M in models.items():
            residual,zero,rank=discrepancy(M,x,mode)
            count=representation(x,mode).size
            c.writerow([mode,i,D,rank,count,residual,int(rank==count)])
rows=list(csv.DictReader(open('scores.csv')))
seps=list(csv.DictReader(open('distance.csv')))
for mode in ['geometry_primary','affine_direct','geometry_short','without_true']:
 r=[x for x in rows if x['mode']==mode]
 print(mode,'max rate error',max(abs(float(x['errorY'])) for x in r),'joint',sum(int(x['pass']) for x in r))
 if mode=='geometry_primary':
    print('minimum converted RMS half-gap',min(float(x['gap']) for x in r)/np.sqrt(680*4)/2)
 if mode=='without_true':
    print('minimum nonzero amplitude error',min(max(float(x['errorL']),float(x['errorR'])) for x in r))
    print('minimum nonzero timing error',min(abs(float(x['errorY'])) for x in r))
    restricted=[x for x in seps if x['mode']=='affine_direct']
    for x in restricted:print('omitting true geometry',x['case'],x['runnerup'],'ratio',float(x['third'])/float(x['second']))
