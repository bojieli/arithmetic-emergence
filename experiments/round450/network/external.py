import csv, numpy as np
from collections import defaultdict
for window in ['half','315']:
    cell=defaultdict(list)
    for r in csv.DictReader(open('../../round408/clocks/all_scores.csv')):
        if not (int(r['valid']) and int(r['matched'])):continue
        if int(r['s0'])!=(int(r['T'])//2 if window=='half' else 315):continue
        cell[int(r['species']),float(r['amp'])].append((float(r['ratio']),float(r['v'])))
    def coeff(data):
        return np.median([(1-rate**2)/v**2 for rate,v in data])
    common=coeff(cell[1,1.])
    print('window',window,'species-1 coeff',common)
    for key in sorted(cell):
        vals=cell[key]
        profile=coeff(cell[key[0],1.])
        print(key,len(vals),'coeff',coeff(vals))
        for label,q in zip(('common','nominal','profile'),(common,1.,profile)):
            errs=np.array([rate/np.sqrt(1-v*v*q)-1 for rate,v in vals])
            print(label,'median abs/max abs/nfail',np.median(abs(errs)),max(abs(errs)),sum(abs(errs)>.001))
