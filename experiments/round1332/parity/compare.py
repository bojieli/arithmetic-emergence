import csv
from pathlib import Path
cases={int(x['case']):x for x in csv.DictReader(open('summary.csv'))}
n=0
for r in csv.DictReader(open('../../round1316/interference/summary.csv')):
 i=int(r['case'])
 if i not in (0,3) or i not in cases or tuple(float(r[k]) for k in ('h','dt','scale','eps','noise'))!=(1,.125,1,0,1e-6):continue
 q=cases[i]
 err=max(abs(float(r[k])-float(q[l])) for k,l in [('drift','charge'),('retention','retention')])
 rate=abs(float(r['pair'])*1e6-float(q['pair']))
 print(i,'charge and retention error',err,'rate error ppm',rate)
 assert err<1e-8 and rate<.01
 n+=1
print(n,'of 2 available')
