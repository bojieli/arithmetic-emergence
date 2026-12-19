from invert import *
import hashlib
from redact import assemble,get,score,r
h=lambda f:hashlib.sha256(Path(f).read_bytes()).hexdigest()
assert h('sealed.json')==Path('commitment.txt').read_text().strip()
for f in ['prereg.sha256','frozen.sha256','projection.sha256']:
 for line in open(f):
    digest,path=line.split()
    assert digest==h(path)
q=np.load('blind.npz')
for k,x in zip(('y','s','d'),assemble()):
 print(k,'replay max',np.max(abs(q[k]-x)))
 assert np.max(abs(q[k]-x))<1e-8
secret=json.load(open('sealed.json'));pred=json.load(open('forecast.json'))
L,R=(complex(*secret[k]) for k in ('left','right'))
A,B=(complex(*pred[k]) for k in ('left','right'))
S=(R+L)/2;D=(R-L)/2
y=np.array([score(a) for a in get('')])
y88=y[:,r==88].ravel()
print('labels',L,R,'S,D',S,D)
print('R88',y88,'mean',y88.mean(),'nuisance',np.mean(y88-z))
print('R80,88,96 mean',y[:,np.isin(r,[80,88,96])].mean(0))
print('orientation distances',abs(L-R))
print('raw template errors',rms(ctr(y88-predict(S,D))),rms(harm(q['d'])-D.conjugate()*harm(template())))
print('motion',max(np.max(abs(a['x'])) for a in get('')),max(np.max(abs(a['v'])) for a in get('')))
def display(label,A,B,m):
 print(label,'errors L,R',abs(L-A),abs(R-B),'sum,diff',abs(S-(A+B)/2),abs(D-(B-A)/2),'mean',m-y88.mean(),'pass',max(abs(L-A),abs(R-B))<.02 and abs(m-y88.mean())<.025)
display('direct',A,B,pred['mean'])
print('sum-only mean error',pred['sum_only']-y88.mean())
for line in open('../projection/prediction.txt'):
 f=line.split()
 if len(f)==1:
    method=f[0];continue
 display(method+' '+f[0],complex(f[2]),complex(f[4]),float(f[-1]))
print('bounds')
ds,dt=bounds()
for sigma in [1e-7,1e-6]:
 dd=sigma/dt
 m=(np.linalg.norm(X.mean(0))+abs(QS.mean())*(abs(A+B)+ds))*ds+abs(QD.mean())*(abs(B-A)+dd)*dd+.005
 print('odd RMS',sigma,'pair bound',ds+dd,'mean',m)
for N,l in [(32,1),(64,2)]:
 diff=np.array([score(a,N,l)-score(a) for a in get('')])[:,r==88].ravel()
 print('control',N,l,'max, centered rms',max(abs(diff)),rms(ctr(diff)))
