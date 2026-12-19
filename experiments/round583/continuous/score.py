from ranging import *
import hashlib
folder=Path('../../round579/compact')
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
for filename in ('prediction.txt','bias_prediction.txt'):
 for line in open(filename):
    i,k,D,L,R,b,m,*tail=line.split()
    i=int(i);p=cases[i];dist=truth[i]
    n={260:540,280:568,290:572}[dist]
    controls=Path(f'../../round{n}/compact/data')
    uni=np.load(controls/f'b_{dist}_0_flat_2_0.05_1100.npz')
    z=rate(np.load(controls/('b_260_0_cut_2_0.05_1100.npz' if dist==260 else f'b_{dist}_-1_blind_2_0.05_1100.npz')),uni)
    y=rate(np.load(folder/f'data/case{i}.npz'),uni)
    rows.setdefault(k,[]).append([dist,float(D),float(D)-dist,abs(complex(*p['left'])-complex(L)),abs(complex(*p['right'])-complex(R)),float(m)-y,y-float(b)-z])
for k,v in rows.items():
 a=np.array(v)
 e=abs(a[:,2:])
 print(k,a)
 print('max',e.max(axis=0),'D hit',sum(e[:,0]<1),'full hit',sum(np.all(e<np.array([1,.02,.02,.025,.025]),axis=1)))
