import csv,numpy as np
from collections import defaultdict
records=defaultdict(list)
for row in csv.DictReader(open('out.csv')):
 records[(row['D'],row['kind'],row['h'],row['dt'],int(row['R']),int(row['N']),int(row['step']))].append(row)
def mean(key,col):return np.mean([float(r[col]) for r in records[key]])
print('D kind h dt n raw isolated uniform_ref SD_ur uniform_err aperture_err_ur aperture_err_iso nerr derr')
for k,rows in sorted(records.items()):
 if k[-3:]!=(108,64,1) or k[1]=='rest':continue
 if k[1]=='source':
    print(k[0],'source',*k[2:4],'center minus incoming',*[round(mean(k[:4]+(R,64,1),'raw'),6) for R in (100,108,112)])
    continue
 calc=lambda c:mean(k,c)
 var=lambda c:max(abs(mean(k[:4]+(R,64,1),c)-calc(c)) for R in (100,112))
 ur='uniform_ref'
 print(*k[:4],len(rows),*[round(x,5) for x in [calc('raw'),calc('isolated'),calc(ur),np.std([float(r[ur]) for r in rows]),calc('uniform_err'),var(ur),var('isolated'),calc(ur)-mean(k[:4]+(108,32,1),ur),calc(ur)-mean(k[:4]+(108,64,2),ur)]])
