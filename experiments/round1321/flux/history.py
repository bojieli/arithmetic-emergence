import numpy as np,csv,sys
from pathlib import Path
sys.path.insert(0,'../../round1319/feedback')
from series import pairs,m
def measure(case):
 path=Path(f'case{case}.bin')
 if not path.exists():path=path.with_suffix('.part')
 if not path.exists():return []
 data=np.fromfile(path,dtype='<f8',count=path.stat().st_size//3064*383).reshape(-1,383)
 if len(data)<4801:return []
 u=data[:,8:133]@pairs[case].T/125
 v=data[:,133:258]@pairs[case].T/125
 z=u[:,::2]+1j*u[:,1::2]-1j*(v[:,::2]+1j*v[:,1::2])/m
 phase=np.unwrap(np.angle(z),axis=0)
 dr=(phase[4800:]-phase[2400:-2400])/(phase[2400]-phase[0])-1
 pair=dr[:,0]-dr[:,1]
 failed=np.flatnonzero((abs(pair)>.0005)|(abs(dr).max(axis=1)>.0005))
 print(case,'through',data[-1,0],'first failing end',2400+failed[0]/2 if len(failed) else None,'peak ppm',1e6*abs(pair).max(),1e6*abs(dr).max())
 return [dict(case=case,end=2400+j/2,ordinary=dr[j,0],central=dr[j,1],pair=pair[j],retention=data[4800+j,4]/data[0,2],loss=(data[0,3]-data[4800+j,3])/data[0,1]) for j in range(len(pair))]
rows=sum([measure(i) for i in [0,3,5,6]],[])
if rows:
 with open('history.csv','w') as f:
  w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
