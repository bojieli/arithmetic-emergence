from estimate import *
import sys,hashlib,json
sys.path.append('../compact')
from evaluate import *
q=Path('../compact')
assert hashlib.sha256((q/'sealed.json').read_bytes()).hexdigest()==(q/'commitment.txt').read_text().strip()
pairs=json.load(open(q/'sealed.json'))['cases']
L,R=[np.array([complex(*p[k]) for p in pairs]) for k in ('left','right')]
D=np.array([p['distance'] for p in pairs])
z={260:.3828215792480447,280:.2488948869106694,290:.2108798998191842}
uniform={260:540,280:568,290:572}
ref=np.load('../../round544/compact/data/a_0_0_rest_2_0.05_1100.npz')
slope=lambda x:x[t]@d
def rate(i):
    a=np.load(q/'data'/f'case{i}.npz')
    uni=np.load(f'../../round{uniform[D[i]]}/compact/data/b_{D[i]}_0_flat_2_0.05_1100.npz')
    g=field(a,0,64,1);u=field(uni,0,64,1)
    v=a['v'][t];kin=w@((np.sqrt(1-v*v)-1)[:,None]*(1+g))
    return 1e6*(slope(a['phi']-uni['phi'])/slope(ref['phi'])-w@(g-u)-kin)[r==88][0]
y=np.array([rate(i) for i in range(5)])
print('truth',D,L,R,y)
for nm in variants:
    rows=[line.split() for line in open('prediction.txt') if line.split()[0]==nm]
    errors=[]
    for _,j,k,a,b,bias,m,res,alt in rows:
        i=int(j);err=abs(complex(a)-L[i]),abs(complex(b)-R[i]),abs(float(m)-y[i]),abs(float(bias)-y[i]+z[D[i]])
        hit=int(k)==D[i]
        errors.append((*err,hit,hit and max(err[:2])<.02 and max(err[2:])<.025,float(alt)/float(res),float(alt)-float(res)))
    errors=np.array(errors)
    print(nm,'max',errors[:,:4].max(axis=0),'hits pass',errors[:,4:6].sum(axis=0),'min ratio gap',errors[:,6:].min(axis=0))
    if nm=='primary':print(errors)
x=np.load(q/'blind.npz')['raw']
models={k:Project(path) for k,path in folders.items()}
for i in range(5):
    restricted={k:c for k,c in models.items() if k!=D[i]}
    k,a,b,_,m,res,alt=next(estimate(x[...,i:i+1],restricted))
    print('omitted',D[i],'inferred',k,'ratio',alt/res,'amp err',abs(a-L[i]),abs(b-R[i]),'timing err',m-y[i])
