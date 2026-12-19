from simulate import *
import csv
rows=[]
for path in sorted(Path('data').glob('*.csv')):
 a=np.genfromtxt(path,delimiter=',',names=True)
 h,d,k,b=path.stem.split('_')
 row=dict(h=h,div=d,kind=k,b=b,drift=max(abs(a['total']/a['total'][0]-1)),ret=min(a['inner']/a['non']),launch=min(a['inner']/a['non'][0]))
 for m in 'ab':
  q=a[m+'r']-1j*a[m+'i']
  row['amplitude_'+m]=max(abs(abs(q/q[0])-1))
 rows.append(row)
with open('audit.csv','w') as out:
 w=csv.DictWriter(out,rows[0]);w.writeheader();w.writerows(rows)
for x in rows:
 if float(x['b'])==0:print(x)
