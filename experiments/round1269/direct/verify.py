from decimal import Decimal as D
from pathlib import Path
import csv
z={}
for row in Path('results.txt').read_text().splitlines():
 n,j,b,d,v,t=row.split();assert int(d)==40 and int(t)<=4000
 z[int(n),int(j),int(b)]=D(v)
assert len(z)==10
for n in [19,31,51,101]:
 a,c=[z[n,j,1152] for j in [6,7]]
 p=(a/c).ln()/D(2).ln()
 print(n,a,c,float(p))
 assert abs(p-(n-2))<D('.02')
for j in [6,7]:assert z[101,j,1152]==z[101,j,1536]
check=next(r for r in csv.DictReader(open('../../round1162/winding/direct.csv')) if (r['N'],r['label'],r['j'],r['dt'])==('19','1','9','0.05'))
assert abs(D(Path('control.txt').read_text().split()[4])/D(check['eps'])-1)<D('1e-22')
