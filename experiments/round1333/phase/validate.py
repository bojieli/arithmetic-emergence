import numpy as np,sys,subprocess,json,csv
from pathlib import Path
for case in [3,4]:
 x=np.fromfile(f'../../round1332/parity/case{case}.bin',dtype='<f8').reshape(-1,17)
 p=Path('replay.test');np.repeat(x[:,None,[1,2,4,3,*range(8,17)]],5,axis=1).tofile(p)
 a=json.loads(subprocess.check_output([sys.executable,'analyze.py',str(p)]))
 ref=next(r for r in csv.DictReader(open('../../round1332/parity/summary.csv')) if int(r['case'])==case)
 for r in a['rows']:
  for k in ['energy','retention','charge','individual','pair']:assert abs(r[k]-float(ref[k]))<1e-9
 print(case,a['rows'][0]);p.unlink()
