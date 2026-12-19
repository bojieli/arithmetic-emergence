import csv
from collections import defaultdict
data=defaultdict(dict)
for row in csv.DictReader(open('retarded.csv')):
 if row['T']!='1100' or row['start']!='900':continue
 p=row['p'];s=int(row['side'])
 key=(row['D'],p[s],p[1-s])
 if s and p[0]==p[1]:continue
 data[key][(row['kind'],int(row['j']),float(row['h']),float(row['dt']),int(row['width']))] = row
print('D receiver source     h2 dt=.05 scalar kin residual ratio gradient minamp   dt .2/.1/.05 ratios, fine h ratio, h2dt.2 phase range, aperture range dt.1, unscaled')
for k,g in sorted(data.items()):
 def r(h=2,dt=.1,j=0,W=40,style='pair'):
    return g.get((style,j,h,dt,W),{})
 def ratio(*args,**kw):return float(r(*args,**kw).get('ratio','nan'))
 phase=[ratio(dt=.2,j=j) for j in (0,1,-1)]
 aperture=[ratio(W=w) for w in (30,40,50)]
 row=r(dt=.05) or r()
 print(*k, *['%.5g'%float(row[t]) for t in ['retarded','kinetic','corrected','ratio','gradient','amp']], *['%.5g'%x for x in [ratio(dt=.2),ratio(),ratio(dt=.05),ratio(h=1.5),min(phase),max(phase),min(aperture),max(aperture),ratio(dt=.2,style='unscaled')]])
