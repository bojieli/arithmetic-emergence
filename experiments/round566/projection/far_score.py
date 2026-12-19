from run import *
import os,hashlib
os.chdir('../compact/far')
sys.path.insert(0,'.')
from redact import get,score,r
assert hashlib.sha256(Path('sealed.json').read_bytes()).hexdigest()==Path('commitment.txt').read_text().strip()
z=json.load(open('sealed.json'))['cases']
L,R=[np.array([complex(*pair[k]) for pair in z]) for k in ('left','right')]
y=np.array([score(v) for v in get('')])[:,r==88].ravel()
print('truth',L,R,y)
z0=.18573576632914188
records={}
for line in open('../../projection/far_prediction.txt'):
    model,i,k,l,r,b,m,*sv=line.split()
    records.setdefault((model,k),[]).append((abs(complex(l)-L[int(i)]),abs(complex(r)-R[int(i)]),float(m)-y[int(i)],y[int(i)]-float(b)-z0))
for name,rows in records.items():
    mat=np.array(rows);print(name,'passes',np.sum((np.max(mat[:,:2],axis=1)<.02)&(abs(mat[:,2])<.025)))
    print('max',np.max(abs(mat),axis=0),'rms',np.mean(mat**2,axis=0)**.5)
p=predict((L+R)/2,(R-L)/2)
print('even with true L,R transferred timing errors',p[3]-y,'and true zero',p[2]+z0-y)
