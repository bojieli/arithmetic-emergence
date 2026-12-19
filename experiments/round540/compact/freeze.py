from pathlib import Path
import csv,numpy as np,hashlib,sys
D=int(sys.argv[1]);root='far' if D==300 else 'tide'
out=Path('far' if D==300 else '.')
files=[Path('..')/root/f'{f}_102_{j}.npz' for f in ('full','taper') for j in range(5)]
files.append(Path('..')/root/'baseline.npz')
assert all(p.exists() for p in files)
with open(out/'predictions.csv','x') as fp:
 c=csv.writer(fp);c.writerow(['file','sha256','R80','R88','R96'])
 for p in files:
    h=hashlib.sha256(p.read_bytes()).hexdigest()
    a=np.load(p)
    vals=a['net'] if p.stem!='baseline' else a['baseline']
    c.writerow([p,h,*vals])
