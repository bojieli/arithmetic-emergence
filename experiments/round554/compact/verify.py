from invert import *
import hashlib
from redact import assemble,score,get,r
h=lambda path:hashlib.sha256(Path(path).read_bytes()).hexdigest()
assert h('sealed.json')==Path('commitment.txt').read_text().strip()
assert h('blind.npz')==Path('blind.digest').read_text().strip()
for f in ['prereg.sha256','frozen.sha256']:
 for row in open(f):
    digest,path=row.split()
    assert h(path)==digest
payload=json.loads(Path('sealed.json').read_text())
a=np.array([payload[k] for k in ('real','imag')])
b=json.loads(Path('forecast.json').read_text())
u=np.array([b[k] for k in ('real','imag')])
q=np.load('blind.npz')
for k,x in zip(['y','s'],assemble()):
 print('replay max',k,np.max(abs(x-q[k])))
 assert np.max(abs(x-q[k]))<1e-8
y=np.array([score(v) for v in get('')])
y88=y[:,r==88].ravel()
print('truth',a,'modulus',np.linalg.norm(a),'phase',np.arctan2(a[1],a[0]))
print('observed rates',y88,'mean',y88.mean(),'nuisance',(y88-z).mean())
print('direct',u,'mean',b['mean'],'nuisance',b['nuisance'])
print('errors',np.linalg.norm(a-u),b['mean']-y88.mean(),'pass',np.linalg.norm(a-u)<.01 and abs(b['mean']-y88.mean())<.01)
print('sensitivity shell max',max(np.max(abs(score(v)-score(v,32))) for v in get('')),max(np.max(abs(score(v)-score(v,64,2))) for v in get('')))
res=y88-z-X@a-Q*(a@a)
print('model errors observed a',rms(res),rms(ctr(res)),res.mean())
for count in range(2,6):
 errors=[];bounds=[];bounds0=[];post=[]
 for sel in combinations(range(5),count):
    idx=np.array(sel)
    v,yh,err,sv=solve(q['y'],idx)
    eps=rms(ctr(res[idx]))
    bound=lambda e:np.sqrt(count)*(e+1.1**2*rms(ctr(Q[idx])))/sv[-1]
    if count>2:
        errors.append(np.linalg.norm(v-a));bounds.append(bound(.005));post.append(bound(eps));bounds0.append(bound(0))
    else:
        print('two',sel,'strip halfwidth',np.sqrt(2)*(.005+1.1**2*rms(ctr(Q[idx])))/sv[0])
 if count>2:
    print('subsets',count,'max obs',max(errors),'linearization bound',max(bounds0),'full .005 bound',max(bounds),'post worst',max(post))
print('mean sensitivity radius .005',max(bounds)*(np.linalg.norm(X.mean(0))+abs(Q.mean())*(2*np.linalg.norm(u)+max(bounds)))+.005)
for row in open('projection.sha256'):
 digest,path=row.split();assert h(path)==digest
for line in open('../projection/prediction.txt'):
 fields=line.split()
 if len(fields)==1:
    label=fields[0];continue
 amp=complex(fields[2]);mean=float(fields[-1])
 print('other',label,fields[0],'amplitude error',abs(amp-complex(*a)),'mean error',mean-y88.mean(),'nuisance error',float(fields[4])-(y88-z).mean())
print('R88 controls, phase max')
for N,l in [(32,1),(64,2)]:
 diff=np.array([score(v,N,l)-score(v) for v in get('')])[:,r==88].ravel()
 print('N,l',N,l,np.max(abs(diff)),rms(ctr(diff)))
print('shape controls')
for v in get('w_'):
 print(np.max(abs(v['fixed_64_2'][:,:2]/v['fixed_64_0'][:,:2]-v['fixed_32_2'][:,:2]/v['fixed_32_0'][:,:2])))
print('mean per shell',y[:,np.isin(r,[80,88,96])].mean(0))
