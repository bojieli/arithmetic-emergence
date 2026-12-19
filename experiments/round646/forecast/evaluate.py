from pathlib import Path
import numpy as np,hashlib
p=Path('../../round641/native/forecast.txt')
assert hashlib.sha256(p.read_bytes()).hexdigest()=='78a350d1e2736221ce253061436d76d83626858ab633e7ba7b22490f33a47c04'
for row in p.read_text().splitlines():
 seed,label,a,b,z,*_=row.split()
 if int(seed)<646:continue
 f=Path(f"{'all' if label=='full' else label}_{seed}_.05.txt")
 if not f.exists() or len(f.read_text().splitlines())<41:continue
 t,e=np.loadtxt(f,usecols=(0,6)).T
 if t[-1]<20000:continue
 m=np.median(e[(t>=5000)&(t<=20000)])
 x=next(iter(t[e<.99*m]),None)
 if x:print(seed,label,int(z),x,round(100*(int(z)/x-1),3),round(100*(934000/x-1),3),abs(int(z)/x-1)<.05)
