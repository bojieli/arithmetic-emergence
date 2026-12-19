import numpy as np, csv, sys
def load(style):return [q for q in csv.DictReader(open(style+'.csv'))]
for f in sys.argv[1:]:
 print(f,'w,h,dt,D,v,observed,pathErr,%slowdown,ampRMS,breathingRMS,phaseMax,jitter')
 for r in sorted(load(f),key=lambda u:(u['w'],u['h'],u['dt'],u['v'],float(u['D']))):
    if r['start']!='0' or r['end']!='120' or r['key']!='track':continue
    print(*(r[k] for k in ['w','h','dt','D','v']),*(f'{float(r[k])*m:.5g}' for k,m in zip(['speed','err','fraction','amp','breathing','phase','jitter'],[1,1,100,1,1,1,1])))
