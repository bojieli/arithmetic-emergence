from ranging import *
import hashlib
folder=Path('../compact')
assert hashlib.sha256((folder/'sealed.json').read_bytes()).hexdigest()==(folder/'commitment.txt').read_text().strip()
cases=json.load(open(folder/'sealed.json'))['cases']
truth=np.array([p['distance'] for p in cases])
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
    k,i,D,L,R,b,m,*tail=line.split()
    i=int(i);p=cases[i];dist=truth[i]
    uni=np.load(folder/f'data/flat{i}.npz')
    z=rate(np.load(folder/f'data/zero{i}.npz'),uni)
    y=rate(np.load(folder/f'data/case{i}.npz'),uni)
    rows.setdefault(k,[]).append([dist,float(D),float(D)-dist,abs(complex(*p['left'])-complex(L)),abs(complex(*p['right'])-complex(R)),float(m)-y,y-float(b)-z,y,z])
for k,v in rows.items():
 a=np.array(v)
 e=abs(a[:,2:7])
 print(k,a)
 print('max',e.max(axis=0),'D hit',sum(e[:,0]<1),'full hit',sum(np.all(e<np.array([1,.02,.02,.025,.025]),axis=1)))
 print('rms',np.sqrt(np.mean(e**2,axis=0)))
