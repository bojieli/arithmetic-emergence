from once import *
import json,hashlib
sys.path.append('../compact')
import redact
redact.root=Path('../compact/data')
assert hashlib.sha256(Path('../compact/sealed.json').read_bytes()).hexdigest()==Path('../compact/commitment.txt').read_text().strip()
z=json.load(open('../compact/sealed.json'))['cases']
L,R=[np.array([complex(*pair[k]) for pair in z]) for k in ('left','right')]
y=np.array([redact.score(v) for v in redact.get('')])[:,redact.r==88].ravel()
c=Once(empirical)
print('truth',L,R,y)
print('baseline, Bx, By, Qu, Qv',c.c[0],c.L[0],c.byj[0],c.qj[0],c.Dj[0])
records={}
for line in open('prediction.txt'):
    model,i,k,l,r,b,m=line.split()
    records.setdefault((model,k),[]).append((abs(complex(l)-L[int(i)]),abs(complex(r)-R[int(i)]),float(m)-y[int(i)],y[int(i)]-float(b)-c.c[0]))
for name,rows in records.items():
    print(name,'errors L R mean corrected')
    mat=np.array(rows);print(mat)
    print('max',np.max(abs(mat),axis=0),'rms',np.mean(mat**2,axis=0)**.5)
f=np.load('../compact/blind.npz')
for d,t in [('u',c.template[:,:,0]),('v',c.d[:,:,0])]:
    n=len(t)
    w=np.hanning(n)[:,None]
    F=np.fft.fftfreq(n)*2*np.pi
    out=np.fft.fft(t*w,axis=0)
    out[(F<=-.5)|(F>=-.25)]=0
    adj=n*w*np.fft.ifft(out,axis=0)/np.sum(abs(out)**2)
    print('noise gain',d,np.linalg.norm(adj))
