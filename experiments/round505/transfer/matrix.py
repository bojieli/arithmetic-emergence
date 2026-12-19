import csv, pathlib
def rows():
 for src in ('../../round496/freefall','../../round502/strong'):
  with open(src+'/retarded.csv') as f:
   for r in csv.DictReader(f):
    if r['kind']=='pair' and r['width']=='40' and r['start']=='900' and r['D']=='220' and r['j']=='0' and float(r['h'])==2:
     yield (r['p'][::1-2*int(r['side'])],float(r['dt'])),r
data=dict(rows())
for key in ['ratio','corrected','kinetic']:
 for dt in [.2,.1,.05]:
  print(key,dt)
  for a in 'abcd':
   print(a,*[round(float(data.get((a+b,dt),{}).get(key,'nan'))*(1 if key=='ratio' else 1e6),5) for b in 'abcd'])
