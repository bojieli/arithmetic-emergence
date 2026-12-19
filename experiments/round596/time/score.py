from timing import *
import hashlib
folder=Path('../compact')
assert hashlib.sha256((folder/'sealed.json').read_bytes()).hexdigest()==(folder/'commitment.txt').read_text().strip()
cases=json.load(open(folder/'sealed.json'))['cases']
sys.path.append(str(folder))
from evaluate import *
rest=np.load('../../round544/compact/data/a_0_0_rest_2_0.05_1100.npz')
slope=lambda x:x[t]@d
def rate(a,uni):
    g=field(a,0,64,1);u=field(uni,0,64,1)
    v=a['v'][t];kin=w@((np.sqrt(1-v*v)-1)[:,None]*(1+g))
    return 1e6*(slope(a['phi']-uni['phi'])/slope(rest['phi'])-w@(g-u)-kin)[r==88][0]
rows={}
for line in open('prediction.txt'):
    k,i,D,L,R,b,m,T,G,ratio=line.split()
    i=int(i);p=cases[i];dist=p['distance']
    uni=np.load(folder/f'data/flat{i}.npz')
    z=rate(np.load(folder/f'data/zero{i}.npz'),uni)
    y=rate(np.load(folder/f'data/case{i}.npz'),uni)
    rows.setdefault(k,[]).append([int(T)-p['start'],float(G)-p['gain'],float(G)/p['gain']-1,float(D)-dist,abs(complex(*p['left'])-complex(L)),abs(complex(*p['right'])-complex(R)),float(m)-y,y-float(b)-z,float(ratio),y,z])
for k,v in rows.items():
 a=np.array(v);e=abs(a[:,:8])
 if k in ['primary','alias']:print(k,a)
 print(k,'max',e.max(axis=0),'hits by criterion',np.sum(e<np.array([1,.02,.01,1,.02,.02,.025,.025]),axis=0),'joint strict',sum(np.all(e<np.array([1,.02,.01,1,.02,.02,.025,.025]),axis=1)),'min ratio',a[:,8].min())
c=Fit()
x=np.load(folder/'blind.npz')['raw']
for i,p in enumerate(cases):
    T=p['start']-400
    print('diagnostics',i,*diagnostics(c,x[...,i],p['distance'],complex(*p['left']),complex(*p['right']),p['gain'],T))
    vals=c.search(x[...,i])
    print('start candidates',400+np.argsort(vals)[:5],'true',p['start'])
