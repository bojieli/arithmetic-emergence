from analyze import *
import subprocess,hashlib
done=set()
for p in sorted(Path('.').glob('points*.npz')):
 with np.load(p,allow_pickle=False)as f:done.update(f.files)
todo=[name for name in names() if name not in done and Path(name+'.bin').exists()]
groups=[]
for n in todo:
 if not groups or sum(Path(k+'.bin').stat().st_size for k in groups[-1])>55*1024**2:groups.append([])
 groups[-1].append(n)
for g in groups:
 key='%02d'%(1+len(list(Path('.').glob('points*.npz'))))
 subprocess.run([sys.executable,'pack.py',key,*g],check=True)
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
rows=[]
for p in sorted(Path('.').glob('points*.npz')):
 rows.append(digest(p)+'  '+p.name)
 with np.load(p,allow_pickle=False)as f:
  for key in f.files:
   d=Path(key+'.bin')
   if d.exists():assert digest(d)==hashlib.sha256(f[key].astype('d').tobytes()).hexdigest()
Path('points.sha256').write_text('\n'.join(rows)+'\n')
