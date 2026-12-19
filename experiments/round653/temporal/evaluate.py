from pathlib import Path
import numpy as np,hashlib
p=Path('../../round641/native/second.txt')
assert hashlib.sha256(p.read_bytes()).hexdigest()=='1a20213b329a3560e87690c3f05ce484f1387c0212085f4c8e447119f9b70337'
for row in p.read_text().splitlines():
 if len(row.split())<3:continue
 seed,amp,z,*_=row.split()
 f=Path(f'all_{seed}_.025.txt')
 if not f.exists() or len(f.read_text().splitlines())<41:continue
 t,e=np.loadtxt(f,usecols=(0,6)).T
 m=np.median(e[(t>=5000)&(t<=20000)])
 x=next(iter(t[e<.99*m]),None)
 if x:print(seed,amp,int(z),x,round(100*(int(z)/x-1),3),round(100*(934000/x-1),3),abs(int(z)/x-1)<.05,t[-1])
