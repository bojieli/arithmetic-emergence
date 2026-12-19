import numpy as np,csv
from pathlib import Path
def rate(n,k):
 rows=csv.DictReader(open(Path(f'../../round{n}/compact/timing.csv')))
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
 path=Path('../../round563/compact')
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
 for n in [1,2,3,4,8,16,64]:
    yield 'both'+str(n),0,n,slice(None),0
    if n>=2:yield 'inner'+str(n),0,n,0,0
 for offset in [1,4,10,40]:
    yield 'offset'+str(offset),0,16,slice(None),offset
 for t in [100,200,300,400,500,600]:
    yield 'at'+str(400+t),t,2,slice(None),0
if __name__=='__main__':
 q=np.load('blind.npz')
 with open('forecast.csv','x') as f:
    c=csv.writer(f);c.writerow('kind mode case L R rate least_sv misfit'.split())
    for key,e,o in matrices():
        for mode,j,n,r,k in options():
            for b in range(5):c.writerow([key,mode,b,*estimate(e[j:j+n,r],o[j:j+n,r],q[key][j+k:j+k+n,r,:,b])])
