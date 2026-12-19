import csv,numpy as np,hashlib,sys
from pathlib import Path
sys.path.insert(0,'..')
from evaluate import t,d,r,w,field
sel=np.isin(r,[80,88,96])
ref=np.load('../../../round547/compact/data/a_0_0_rest_2_0.05_1100.npz')
uni=np.load('../../../round547/compact/data/b_260_0_flat_2_0.05_1100.npz')
slope=lambda x:x[t]@d
def score(a,N=64,l=1):
 g=field(a,0,N,l)[:,sel];u=field(uni,0,N,l)[:,sel]
 v=a['v'][t];kin=w@((np.sqrt(1-v*v)-1)[:,None]*(1+g))
 return 1e6*(slope(a['phi']-uni['phi'])/slope(ref['phi'])-w@(g-u)-kin)
rms=lambda x:np.sqrt(np.mean(abs(x)**2,axis=0))
assert hashlib.sha256(Path('frozen.npz').read_bytes()).hexdigest() in Path('predictions.txt').read_text()
pred=np.load('frozen.npz');out={}
J=[0,1,2,-2,-1]
with open('timing.csv','w') as f:
 c=csv.writer(f);c.writerow('label j R observed forecast error'.split())
 for k in ['both','mixed']:
    a=[np.load(f'data/b_260_{j}_{k}_2_0.05_1100.npz') for j in J]
    y=np.array([score(p) for p in a]);p=pred[k];out[k]=y
    print(k,'means, pred, SD, pred, mean errors, rms, centered, pass',y.mean(0),p.mean(0),y.std(0),p.std(0),(y-p).mean(0),rms(y-p),(y-p).std(0),rms(y-p)[1]<.005)
    print('j',y[:,1],p[:,1])
    print('max x,v',np.max(abs(np.array([b['x'] for b in a]))),np.max(abs(np.array([b['v'] for b in a]))))
    print('quadrature and derivative control max',max(np.max(abs(score(b,32)-score(b))) for b in a),max(np.max(abs(score(b,64,2)-score(b))) for b in a))
    for i,j in enumerate(J):
        for m,R in enumerate([80,88,96]):c.writerow([k,j,R,y[i,m],p[i,m],y[i,m]-p[i,m]])
c60=(out['both']+pred['full'])/2-out['mixed']
print('contrast observed',c60.mean(0),c60.std(0),'predicted',pred['C'].mean(0)/2)
print('contrast errors cosine, additive, constant, pass',rms(c60-pred['C']/2),rms(c60),rms(c60-pred['C']),rms(c60-pred['C']/2)[1]<.005)
print('inferred cos',1-c60.mean(0)/pred['C'].mean(0))
