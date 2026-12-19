import numpy as np,json,csv
from pathlib import Path
def read(n,k,col='calibrated'):
 rows=csv.DictReader(open(Path(f'../../round{n}/compact/timing.csv')))
 return np.array([float(x[col]) for x in rows if (k is None or x['name' if n!=550 else 'label']==k) and int(x['R'])==88])
z=read(540,'cut')
p=read(540,'mirror');n=read(544,'minus');u=read(550,'ii')
F=(p-n)/2;G=u-(p+n)/2;QS=(p+n)/2-z
QD=read(547,None,'centered')-z
X=np.column_stack((F,G))
ctr=lambda x:x-np.mean(x,axis=0)
rms=lambda y:np.sqrt(np.mean(abs(y)**2))
J=[0,1,2,-2,-1]
src=Path('../../round547/compact/data')
def template():
 data=[np.load(src/f'w_b_260_{j}_opp_2_0.05_1100.npz') for j in J]
 return np.stack([a['fixed_64_1'][:,:2]/a['fixed_64_0'][:,:2] for a in data],axis=2)
def harm(d):return np.fft.fft(d,axis=2)[:,:,1]/5
def predict(S,D):return z+X@np.array([S.real,S.imag])+QS*abs(S)**2+QD*abs(D)**2
def solve(y,d):
 S=complex(*np.linalg.lstsq(ctr(X),ctr(y-z),rcond=None)[0])
 T=harm(template());B=harm(d)
 D=np.conj(np.vdot(T,B)/np.vdot(T,T))
 return S,D
def bounds():
 # Prior constraint |S|²+|D|²≤1.21. Norms of centered curvature may be bounded by the larger of the two.
 sigma=np.linalg.svd(ctr(X),compute_uv=False)[-1]
 e=.005
 ds=(e+1.21*max(rms(ctr(QS)),rms(ctr(QD))))*np.sqrt(5)/sigma
 dt=rms(harm(template()))
 print('S bound for .005 ppm RMS',ds,'D harmonic RMS',dt,'D bound for harmonic errors 1e-7 and 1e-6',1e-7/dt,1e-6/dt)
 return ds,dt
if __name__=='__main__':
 b=np.load('blind.npz')
 y,d=b['y'],b['d'];S,D=solve(y,d)
 ds,dt=bounds()
 out=dict(left=[(S-D).real,(S-D).imag],right=[(S+D).real,(S+D).imag],mean=float(predict(S,D).mean()),sum_only=float(predict(S,0).mean()))
 print('S,D',S,D,'forecast',out)
 print('residuals timing, D harmonic',rms(ctr(y-predict(S,D))),rms(harm(d)-np.conj(D)*harm(template())))
 with open('forecast.json','x') as f:json.dump(out,f,sort_keys=True)
