import numpy as np
import sys,math,json
from pathlib import Path
sys.path.insert(0,str(Path('../motion')))
import run
def deriv(y,idx):return np.gradient(y)[idx]
def L(k):
 a=sum(w*(1-np.cos(j*k)) for j,w in zip([1,4,6,9,11,14,16],[73920,13860,-9240,-2464,2016,264,-231]))/(4*78125)
 t=2-2*np.cos(5*k)
 return a,t/25+t*t/300
def phases(d):
 z=np.loadtxt(d['name']+'.dat');T=d['T'];m=d['m'];dt=d['dt']
 t=z[:,0];h=z[:,1:65].T;g=z[:,65:].T
 R=d['R'];A=h[30];W=h[59]/A
 snap=np.fromfile(d['name']+'.bin',dtype=np.float64).reshape((T+1,13,5,5,2))
 raw=snap[...,0];P=snap[...,1]
 # Same Gauss nodes as the solver, representing the canonical coordinate transformation.
 x=[.046910077030668,.230765344947158,.5,.769234655052842,.953089922969332]
 y=[.118463442528095,.239314335249683,.284444444444444,.239314335249683,.118463442528095]
 lin=d['group']=='free'
 Q=raw.copy() if lin else raw*sum(v*np.exp(-np.tanh(r*raw)-.5*np.tanh(r*raw)**2) for r,v in zip(x,y))
 a=np.fft.fft(Q,axis=-1)/5;b=np.fft.fft(P,axis=-1)/5
 F=m*a[...,1]+1j*b[...,1];B=m*a[...,1]-1j*b[...,1]
 S=raw.mean(axis=-1)
 # Grid centered on nearest observed W. Linearly interpolate complex values before taking phase.
 delta=W-np.rint(W)
 def center(v,shift=0,axis=0):
    p=(6+shift+np.floor(delta)).astype(int)
    l=delta-np.floor(delta);i=np.arange(len(l))
    return (1-l)*v[i,p,axis]+l*v[i,p+1,axis]
 Z=center(F);pt=g[8]+1j*g[9]
 err=float(np.max(abs(pt-Z))/np.max(abs(pt)))
 assert err<1e-5,err
 ph=-np.unwrap(np.angle(Z));s=center(S);velocity=np.gradient(W)
 k=.5*np.angle(center(F,1)*center(F,-1).conjugate())
 curv=(6*abs(Z)-sum(abs(center(F,0,i)) for i in range(1,5))-abs(center(F,-5))-abs(center(F,5)))/(25*abs(Z))
 C=np.ones_like(s) if lin else np.exp(np.tanh(s)+.5*np.tanh(s)**2)
 V=np.ones_like(s) if lin else np.exp(.5*np.tanh(4*np.tanh(s)))
 def estimate(C,V,L0=0):
    u,r=L(k)
    f=C*np.sqrt(m*m+u+V*(r+L0))
    return 2/dt*np.arcsin(.5*dt*f)-velocity*k
 y0=estimate(1,1);y1=estimate(C,V);y2=estimate(C,V,curv)
 rms=np.sqrt(g[13]/g[1]-(g[12]/g[1])**2)
 mid=t>=T/2
 # Linear-fit weighting is the integral against the discrete ramp coefficients.
 def fit(y):return run.fit(t[mid],y[mid])[0]
 def avg(y):return fit(np.r_[0,np.cumsum((y[1:]+y[:-1])/2)])
 vel=fit(W)
 metrics=dict(freq=fit(ph),v=vel,aperture=fit(-np.unwrap(np.angle(g[4]+1j*g[5]))),
        s=avg(s),scalar_rms=avg((s-avg(s))**2)**.5,k=avg(k),
        curv=avg(curv),harmonic=avg(2*h[31]/A),reverse=avg(abs(center(B)/Z)**2),
        radial_velocity=avg(np.gradient(rms)/rms),width=avg(1/rms**2),
        breath=avg((np.gradient(rms)/rms)**2)**.5,direct=avg(y0),scalar=avg(y1),shape=avg(y2),
        rest_scalar=avg(C*m),doppler=avg(velocity*k),point_check=err,min_point=float(np.min(abs(Z)/abs(Z[0]))))
 return metrics
def model(z):
 # Ten stationary R16 samples, equal weight. Standardized ridge penalty 0.1 per feature, intercept unpenalized.
 fields=['s','curv','harmonic','reverse','breath','radial_velocity','width']
 train=[x for x in z if x['R']==16 and x['k']==0 and x['group']!='free']
 def X(rows):return np.array([[x['metrics'][k] for k in fields] for x in rows])
 u=X(train);mu=u.mean(0);sd=u.std(0);u=(u-mu)/sd
 target=np.array([x['metrics']['freq']-x['metrics']['scalar'] for x in train])
 b=np.linalg.solve(u.T@u+.1*np.eye(len(fields)),u.T@(target-target.mean()))
 estimates=(X(z)-mu)/sd@b+target.mean()
 for x,val in zip(z,estimates):
    r=x['metrics'];r['conditioned']=float(r['scalar']+val)
 return dict(fields=fields,coefficients=b.tolist(),mu=mu.tolist(),sd=sd.tolist(),bias=float(target.mean()))
def read(partial):
 z=[]
 for d in json.load(open('plan.json')):
    if partial and not Path(d['name']+'.dat').is_file():continue
    row,_=run.inspect(d);row['metrics']=phases(d)
    z.append(row)
 fit={} if partial else model(z)
 for d in z:
    rest=next(x for x in z if x['group']==d['group'] and x['R']==d['R'] and x['k']==0)
    r=d['metrics'];s=rest['metrics']
    ratios=dict(speed=math.sqrt(1-r['v']**2))
    for k in ['freq','aperture','direct','scalar','shape']+([] if partial else ['conditioned']):
        ratios[k]=r[k]/s[k]
    d['ratios']=ratios
    print(d['name'],*[f'{v:.7g}' for v in (r['k'],r['s'],r['curv'],*ratios.values())])
 return dict(fit=fit,rows=z)
if __name__=='__main__':
 partial='--partial' in sys.argv;v=read(partial)
 if not partial:json.dump(v,open('results.json','w'),indent=1,allow_nan=False)
