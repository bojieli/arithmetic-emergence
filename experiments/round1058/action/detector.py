from test import *
from bound import upper
sys.path.insert(0,'../../round1030/moving')
from apply import record,beta
def alt(q,T,e):
    n='945/impulse' if T==720 else '947/reunion'
    b='863/third' if q=='p' else '860/memory'
    law='high' if e==.008 else 'low'
    a=np.load(f'../../round{b}/isolated_{q}200_.04_1080_2.npy')[:,1]
    z=np.load(f'../../round{n}/{law}_{q}200_.04_{T}_2.npy')[:,1]
    t=np.arange(T+1)
    y,H,_=record(a,z,np.zeros(len(z)),t)
    B=beta['lmp'.index(q)]
    return np.stack([y-t,y-t-H[:,:len(B)]@B])[:,window(T)].mean(1)/e**2
for e in [.008,.004]:
    for q in 'lmp':
        x=np.array([extract(q,T,e,dt=None)for T in [720,960]])
        try:a=np.array([alt(q,T,e)for T in [720,960]])
        except FileNotFoundError: continue
        u,k=np.linalg.solve(x[:,3:5],a)
        print(q,e,'projected and R1027 corrected mean excess, q,k,gap',np.stack([(a[1]*e**2-upper(e))*1e6,u,k,u/k-x[0,0]]))
