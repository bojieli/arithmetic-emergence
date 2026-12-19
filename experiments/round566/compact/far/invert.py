import numpy as np,csv
from pathlib import Path
def rate(n,k):
 rows=csv.DictReader(open(Path(f'../../../round{n}/compact/timing.csv')))
 return next(float(row['centered'] if n==547 else row['calibrated']) for row in rows if row['R']=='88' and row['j']=='0' and (n==547 or row['name' if n!=550 else 'label']==k))
z=rate(540,'cut');p=rate(540,'mirror');n=rate(544,'minus');o=rate(547,'opp');i=rate(550,'ii')
F=(p-n)/2;G=i-(p+n)/2;QS=(p+n)/2-z;QD=o-z
def predict(S,D):return z+F*S.real+G*S.imag+QS*abs(S)**2+QD*abs(D)**2
import json
from scipy.optimize import least_squares
def features(x):
 a,b,c,d=x
 return np.array([1,a,b,a*a,b*b,a*b,c*c,d*d,c*d]),np.array([c,d,a*c,a*d,b*c,b*d])
def matrices():
 path=Path('../../../round563/compact')
 pairs=[(0,0),(1,1),(-1,-1),(-1,1),(1j,1j),(1j,1)]
 for row in json.load(open(path/'sealed.json'))['cases']:
    pairs.append((complex(*row['left']),complex(*row['right'])))
 vectors=[]
 for l,r in pairs:
    S=(l+r)/2;D=(r-l)/2
    vectors.append(features([S.real,S.imag,D.real,D.imag]))
 E,O=map(np.stack,zip(*vectors))
 print('conditioning',np.linalg.cond(E),np.linalg.cond(O))
 for k in ['raw','variance','intensity']:
    y=np.concatenate([np.load(path/f)[k] for f in ['cal.npz','blind.npz']],axis=-1)
    yield k,y[:,:,1]@np.linalg.pinv(E).T,y[:,:,0]@np.linalg.pinv(O).T
def estimate(e,o,y):
 def f(x):
    u,v=features(x)
    return (np.stack([o@v,e@u],axis=-1)-y).ravel()*1e6
 fit=least_squares(f,np.zeros(4),max_nfev=64)
 S=complex(*fit.x[:2]);D=complex(*fit.x[2:])
 sv=np.linalg.svd(fit.jac,compute_uv=False)
 return S-D,S+D,predict(S,D),sv[-1]/np.sqrt(fit.fun.size)*1e-6,np.linalg.norm(fit.fun)*1e-6
def options():
 for n,t,r in [(2,0,slice(None)),(16,0,slice(None)),(8,400,0),(32,400,slice(None)),(64,400,slice(None))]:
    for off,fac,d in [(0,1.,0),(0,1.,1),(40,1.,0),(40,300/260,1)]:
        yield f'n{n}_t{t+400}_delay{off}_diff{d}',t,n,r,off,fac,d
def intercept():
 return next(float(row['calibrated']) for row in csv.DictReader(open('../../../round540/compact/far/timing.csv')) if row['R']=='88' and row['j']=='0' and row['name']=='cut')
if __name__=='__main__':
 q=np.load('blind.npz')
 with open('forecast.csv','x') as f:
    c=csv.writer(f);c.writerow('kind mode case L R rate least_sv misfit baseline_adjusted'.split())
    for key,e,o in matrices():
        for mode,j,n,r,k,fac,d in options():
            even=np.diff(e[j:j+n,r],n=d,axis=0);odd=np.diff(o[j:j+n,r],n=d,axis=0)
            for b in range(5):
                obs=np.diff(q[key][j+k:j+k+n,r,:,b],n=d,axis=0)
                L,R,v,*extra=estimate(even,odd,fac*obs)
                c.writerow([key,mode,b,L,R,v,*extra,intercept()+(v-z)])
