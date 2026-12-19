import csv, numpy as np, re
from pathlib import Path
lines=Path('selftest.txt').read_text().splitlines()
for ix,(label,D,folder) in enumerate([('A',220,''),('A',260,''),('A',300,'held/'),('C',220,'held/')]):
    rows=list(csv.DictReader(open('../../round512/mirror/'+folder+'out.csv')))
    def score(R):
        return np.mean([float(x['uniform_ref']) for x in rows if [x[k] for k in ['kind','D','R','h','dt','N','step']]==['reverse',str(D),str(R),'2','0.05','64','1']])
    obs=np.array([score(R) for R in (100,108,112)])
    if ix>=len(lines):continue
    pred=np.fromstring(lines[ix].split(' corrected [')[1].split(']')[0],sep=' ')
    print(label,D,'obs',obs,'pred',pred,'error',pred-obs)
