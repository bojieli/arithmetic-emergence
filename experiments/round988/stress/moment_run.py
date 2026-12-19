from pathlib import Path
import sys
exec(Path('../../round983/energy/charge.py').read_text().split('q=subprocess')[0].replace('T=1150','T=int(sys.argv[4])'))
from moment import integrate
with subprocess.Popen(['./stressB',str(L),str(h),str(dt),str(T)],stdin=subprocess.PIPE,stdout=subprocess.PIPE) as proc:
 proc.stdin.write(idx.astype('i').tobytes()+f.tobytes()+np.bincount(cl).astype('i').tobytes())
 proc.stdin.close()
 rows=[]
 for n in range(1,round(T/.4)+1):
  a=np.frombuffer(proc.stdout.read(80*L),'d').reshape(10,L)
  rows.append(integrate(n*.4,r[1:],a[:,1:],h))
 assert proc.wait()==0
np.save(f'B{tag}_{h}_{dt}_{T}.npy',rows)
