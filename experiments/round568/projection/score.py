from reconstruct import *
import os,json,hashlib
c=Transfer()
os.chdir('../compact')
sys.path.insert(0,'.')
from redact import get,score,r
assert hashlib.sha256(Path('sealed.json').read_bytes()).hexdigest()==Path('commitment.txt').read_text().strip()
z=json.load(open('sealed.json'))['cases']
L,R=[np.array([complex(*pair[k]) for pair in z]) for k in ('left','right')]
y=np.array([score(v) for v in get('')])[:,r==88].ravel()
z0=score(np.load('data/b_280_-1_blind_2_0.05_1100.npz'))[r==88][0]
print('truth',L,R,y,'zero',z0)
records={}
for line in open('../projection/prediction.txt'):
    model,i,k,l,right,b,m,*sv=line.split()
    records.setdefault((model,k),[]).append((abs(complex(l)-L[int(i)]),abs(complex(right)-R[int(i)]),float(m)-y[int(i)],y[int(i)]-float(b)-z0))
for name,rows in records.items():
    mat=np.array(rows);print(name,'passes',np.sum((np.max(mat[:,:2],axis=1)<.02)&(abs(mat[:,2])<.025)&(abs(mat[:,3])<.025)))
    print('max',np.max(abs(mat),axis=0),'rms',np.mean(mat**2,axis=0)**.5)
    if name==('cpu280','full'):print(mat)
u=(L+R)/2;v=(R-L)/2
b=c.L*u.real+c.byj*u.imag+c.qj*abs(u)**2+c.Dj*abs(v)**2
print('parameters',c.c,c.L,c.byj,c.qj,c.Dj)
print('timing exact inputs',b+c.c-y,'true zero',b+z0-y)
