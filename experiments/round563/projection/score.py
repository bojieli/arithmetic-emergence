from estimate import *
import json,hashlib
sys.path.append('../compact')
import redact
redact.root=Path('../compact/data')
assert hashlib.sha256(Path('../compact/sealed.json').read_bytes()).hexdigest()==Path('../compact/commitment.txt').read_text().strip()
z=json.load(open('../compact/sealed.json'))['cases']
L,R=[np.array([complex(*pair[k]) for pair in z]) for k in ('left','right')]
y=np.array([redact.score(v) for v in redact.get('')])[:,redact.r==88].ravel()
print('truth',L,R,y)
records={}
for line in open('prediction.txt'):
    model,i,k,l,r,b,m,*sv=line.split()
    records.setdefault((model,k),[]).append((abs(complex(l)-L[int(i)]),abs(complex(r)-R[int(i)]),float(m)-y[int(i)],y[int(i)]-float(b)-base.c[0]))
for name,rows in records.items():
    mat=np.array(rows);print(name,'passes',np.sum((np.max(mat[:,:2],axis=1)<.02)&(abs(mat[:,2])<.025)&(abs(mat[:,3])<.025)))
    print('max',np.max(abs(mat),axis=0),'rms',np.mean(mat**2,axis=0)**.5)
    if name[0]=='variance':print(mat)
