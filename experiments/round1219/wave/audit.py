from run import *
import csv
rows=list(csv.DictReader(open('scores.csv')))
assert len(rows)==40
assert len(list(csv.DictReader(open('measured.csv'))))==120
for k in ['drift','sensitivity','tauCheck']:
 print(k,max(abs(float(z[k])) for z in rows))
for a,b in [((.25,4),(.25,8)),((.25,4),(.125,4))]:
 def group(pair):
  return {(r['A'],r['r'],r['start']):r for r in rows if (float(r['h']),int(r['d']))==pair}
 x=group(a);y=group(b)
 assert y.keys()<=x.keys()
 print(a,b,*[max(abs(abs(float(x[k][c]))-abs(float(y[k][c]))) for k in y) for c in ('first','second','gap')])
for row in rows:
 assert int(row['ok'])==int(float(row['A'])<1 or float(row['r'])==1)
 if row['start']=='184':assert float(row['rhoStart'])==float(row['r'])
