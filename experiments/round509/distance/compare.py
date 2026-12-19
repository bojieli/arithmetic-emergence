import csv,numpy as np
from collections import defaultdict
from run import profiles
groups=defaultdict(dict)
for r in csv.DictReader(open('retarded.csv')):
 if r['start']!='900':continue
 p=r['p'][::1-2*int(r['side'])]
 key=p,r['kind'],float(r['dt']),int(r['width']),int(r['D'])
 groups[key][int(r['j'])%5]=[float(r[k]) for k in ('corrected','kinetic','ratio','mind','measured','retarded')]
def tail(p,d):
 f,q=profiles[p[1]]
 scale=1-profiles[p[0]][1]/np.asarray(d)
 X=f(np.asarray(d)*scale)[:,0]
 W=np.fft.rfft(X,axis=-1)/5
 return np.linalg.norm(W,axis=1)[:,1:]*scale[:,None]
print('pair kind dt D mean sd m1 m2 K ratio Dfinal wmeanmaxd wsdmaxd')
for prefix in sorted(set(k[:3] for k in groups)):
 p,kind,dt=prefix
 stats=[]
 for D in (220,260,300):
    def ref(w):return np.array([groups[prefix+(w,D)][j] for j in range(5)])
    data=ref(40)
    e=data[:,0]*1e6
    amps=np.abs(np.fft.rfft(e))[1:]*.4
    K=data[:,1].mean()*1e6
    rat=data[:,2].mean()
    minsep=data[:,3].mean()
    def impact(fn):return max(abs(fn(ref(w)[:,0]*1e6)-fn(e)) for w in (30,50))
    print(*prefix,D,*('%.6f'%v for v in [e.mean(),e.std(),*amps,K,rat,minsep,impact(np.mean),impact(np.std)]))
    stats.append([e.std(),*amps,minsep])
 if p[1]=='b':
    stats=np.array(stats);ds=np.array([220,260,300])
    amp=tail(p,ds)
    end=tail(p,stats[:,-1])
    print('  initial amplitudes k1 k2',amp[0])
    for tag,matrix in [('SD m1 m2',stats[:,:3]),('tail k1 k2',amp),('final tail k1 k2',end),('inverse D^1,2,3',ds[:,None].astype(float)**(-np.arange(1,4)))]:
       print('  ',tag,'ratios to 220',np.round(matrix[1:]/matrix[0],6).tolist())
