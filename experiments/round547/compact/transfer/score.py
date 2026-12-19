from forecast import *
import sys,hashlib
sys.path.insert(0,'..')
from evaluate import t,d,r,w,field
sel=np.isin(r,[80,88,96])
ref=np.load('../data/a_0_0_rest_2_0.05_1100.npz')
uni=np.load('../data/b_260_0_flat_2_0.05_1100.npz')
slope=lambda x:x[t]@d
def residual(a,N=64,l=1):
 g=field(a,0,N,l)[:,sel]
 u=field(uni,0,N,l)[:,sel]
 v=a['v'][t];kin=w@((np.sqrt(1-v*v)-1)[:,None]*(1+g))
 return 1e6*(slope(a['phi']-uni['phi'])/slope(ref['phi'])-w@(g-u)-kin)
rms=lambda x:np.sqrt(np.mean(abs(x)**2))
with open('scores.csv','w') as f:
 c=csv.writer(f);c.writerow('label j R measured forecast independent error'.split())
 for label,(L,R) in settings.items():
    path=Path(label+'.npz')
    assert hashlib.sha256(path.read_bytes()).hexdigest() in Path('predictions.txt').read_text()
    pred=np.load(path)
    q=[np.load(f'data/b_260_{j}_{label}_2_0.05_1100.npz') for j in J]
    y=np.array([residual(a) for a in q]);p=pred['y'];e=y-p
    print(label,'mean, SD, mean error, RMS, centered RMS, independent RMS',y.mean(0),y.std(0),e.mean(0),np.sqrt((e**2).mean(0)),e.std(0),np.sqrt(((y-pred['independent'])**2).mean(0)))
    print('pass',rms(e[:,1])<.005,'numerics max',max(abs(np.array([residual(a,64,2) for a in q])-y).ravel()))
    for i,j in enumerate(J):
        for k,rad in enumerate([80,88,96]):c.writerow([label,j,rad,y[i,k],p[i,k],pred['independent'][i,k],e[i,k]])
    for key in ['x','v']:
        x=np.array([a[key] for a in q]);xp=pred[key]
        print(key,'RMS, predicted, error rel, overlap, pass',rms(x),rms(xp),rms(x-xp)/rms(x),np.mean(x*xp)/rms(x)/rms(xp),rms(x-xp)/rms(x)<.1)
        print(key,'endpoints',x[:,-1],xp[:,-1])
