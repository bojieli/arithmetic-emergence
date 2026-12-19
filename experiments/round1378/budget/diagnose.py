from pathlib import Path
import json,subprocess,base64
for f in Path('results').glob('*/*/*.out'):
 rows=json.loads(f.read_text())
 if max(x['closure'] for x in rows)<10:continue
 code="""import numpy as np,json,hashlib
from measure import velocity,mass
from pathlib import Path
f=Path('%s')
a=np.memmap(f.with_suffix('.raw'),dtype='<f8',mode='r',shape=(30001,5,389))
assert hashlib.sha256(a).hexdigest()==json.loads(f.read_text())['sha256']
P=np.loadtxt('carriers.txt').reshape(8,4,125)[3]
for i in [0,3]:
 q=(a[:,i,134:259]-1)@(P[::2]+1j*P[1::2]).T/125
 z=q[8:-8]-1j*velocity(q)/mass
 step=np.angle(z[1:]*z[:-1].conj())
 gain=abs(z)/abs(z[0])
 j,b=np.unravel_index(gain.argmin(),gain.shape)
 print(f,i,'min gain',gain[j,b],'at',4+j*.5,'branch',b,'min step',step.min(),'max step',step.max())
"""%f.name
 command='cd /dev/shm/ae'+f.parents[1].name+' && echo '+base64.b64encode(code.encode()).decode()+'|base64 -d|OPENBLAS_NUM_THREADS=1 python3'
 print(subprocess.check_output(['mier-connect','ssh',f.parent.name,'--',command]).decode(),end='')
