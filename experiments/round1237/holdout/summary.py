from launch import *
from csv import DictReader
rows=list(DictReader(open('scores.csv')))
assert len(rows)==128
def aggregate(rs,fields):
 return max(abs(float(r[j])) for r in rs for j in fields.split())
def gates(rs):
 return sum(all(int(r[j]) for j in ('analyticOK','measuredOK','loc80','rel80')) for r in rs)
for start in '0','200':
 for method in ['short','phase','lag','fixed']:
    for shape in (1,2,3,4,'all'):
        rs=[r for r in rows if r['start']==start and r['tracker']==method and (shape=='all' or r['sine']==str(shape))]
        print(method,start,shape,len(rs),gates(rs),sum(int(r['n']) for r in rs),*[round(aggregate(rs,keys),7) for keys in ['analytic1 analytic2 analyticPair','measured1 measured2 measuredPair','analyticPair measuredPair','err1 err2','xerr']],*[round(min(float(r[key]) for r in rs),7) for key in ['ret','relative','margin','amp','lo']],aggregate(rs,'hi'),sum(int(r['clips']) for r in rs))
