from generate import *
import csv
with open('scores.csv') as f:rows=list(csv.DictReader(f))
print('fine positive worst over signs: max absolute age errors and cycle-odd/even endpoint components')
for k in ('ground','gauss'):
 for d in ramps:
    z=[r for r in rows if float(r['h'])==.25 and r['k']==k and int(r['d'])==d and r['method']=='positive']
    def pick(tag,quantity):
        rs=sorted([r for r in z if r['tag']==tag],key=lambda r:-float(r['b']))
        return np.array([[float(q[quantity+str(i)]) for i in range(2)] for q in rs])
    E=pick('post','age')
    print(k,d,*[round(np.max(np.abs(x)),6) for x in (pick('post','return'),pick('post','start'),E,pick('same','age'),pick('tail','age'),(E[0]-E[1])/2,(E[0]+E[1])/2)])
print('R1244 peak match vs selected grids')
with open(prev/'scores.csv') as f:
 for a in csv.DictReader(f):
    if a['start']!='0' or int(a['div'])!=4:continue
    r,=[r for r in rows if r['tag']=='orig' and r['d']=='96' and r['method']==a['method'] and r['k']==a['kind'] and r['h']==a['h'] and r['b']==a['b']]
    print(a['kind'],a['method'],a['b'],a['h'],float(a['peak'])-float(r['peak']))
