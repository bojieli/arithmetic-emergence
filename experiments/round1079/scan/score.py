"""Joint scoring R1077/78/79, run from round1079/scan."""
import sys,csv
sys.path.insert(0,'../../round1072/tracker')
from jitter import *
from scipy.integrate import quad
from functools import lru_cache
EPS=.008
t=np.arange(961)
I=window(960)
e0=np.array([1.,0.])
def proj(a,z):
 T=len(z)-1
 y,H,E=record(a,z,np.zeros(T+1),np.arange(T+1))
 assert np.isfinite(H).all() and min(np.diff(y+.046*H[:,2]))>0
 return np.c_[E,H[:,2]]*1e6
def pair(a):
 return str(a)+'.npy',str(a)+'.txt'
def refpath(q,dt):
 if dt==.01:
    base='../../round1077/midpoint/d120' if q=='m' else '../../round1078/width/d60'
    return Path(base)/f'rest_{q}200_.04_980_2'
 base='863/third' if q=='p' else '860/memory'
 return Path('../../round'+base)/f'isolated_{q}200_.04_1080_2'
def moving(q,d,dt):
 if dt==.02:base={60:'../../round1066/sharp',120:'../../round947/reunion',200:'../../round1062/bound'}.get(d,f'd{d}')
 else:base=('../../round1078/width/' if q=='l' else '../../round1077/midpoint/' if d==120 else '')+('fine80' if d==80 else f'd{d}')
 return Path(base)/f'high_{q}200_.04_960_2'
@lru_cache(None)
def read(f):
 z=np.load(str(f)+'.npy')[:,1]
 rec=np.loadtxt(str(f)+'.txt').reshape(-1,2,3,10)[:,0]
 assert len(z)==len(rec)
 W=z.reshape(-1,25,5)@np.exp(4j*np.pi*np.arange(5)/5)
 P=np.r_[0,np.angle((W[1:]*W[:-1].conj()).sum(1))].cumsum()
 assert max(abs(P-rec[:,1,6]))<1e-8
 return z,rec
@lru_cache(None)
def qk(q,j):
 a=read(refpath(q,.02))[0]
 M=[];A=[]
 for T,n in [(720,'945/impulse'),(960,'947/reunion')]:
    z=read(Path('../../round'+n)/f'high_{q}200_.04_{T}_2')[0]
    A.append(proj(a,z)[window(T)].mean(0)@[1,.046]/64)
    M.append(extract(q,T,EPS,j,dt=None)[3:5])
 return np.linalg.solve(M,A)
def interval(rows):
 l,h=-np.inf,np.inf
 for x,y in rows:
    if y>0:h=min(h,-x/y)
    elif y<0:l=max(l,-x/y)
    elif x>0:return np.array([np.inf,-np.inf])
 return np.array([l,h])
def cap(d):
 f=lambda x:2*np.sinh(EPS*x/2)**2
 poly=lambda x:x**3*(10-15*x+6*x*x)
 return 1e6*(d*quad(lambda x:2*f(poly(x))+f(1-2*poly(x)),0,1,epsabs=1e-15)[0]+2*(210-d)*f(1))
# Reuse R1067 null-coordinate optimizer with arbitrary pulse width.
src=Path('../../round1067/inequality/cone.py').read_text()
src='class Wave:'+src.split('class Wave:')[1].split('@lru_cache')[0]
exec(src.replace('self.d={945:150,970:150,947:120,1062:200,1066:60}[n]','self.d=n'))
@lru_cache(None)
def envelope(d):
 w=Wave(d,EPS)
 assert np.exp(-2*EPS)/(2*960)>EPS*3.75/d
 assert abs(1e6*(np.mean(w.W(450))-450)-cap(d)/2)<1e-6
 return 1e6*(w.best(t)[1]-t)
def half(d,U):
 B=cap(d)/2
 u=U[450]-B*e0
 X=U-U[450]-B*e0
 # Necessary coefficient interval for any point age. Monotonicity and
 # rate <=1+epsilon hold even outside the cleared strip.
 increments=np.diff(U,axis=0)
 # One necessary prefix constraint where H reaches its positive peak.
 j=np.argmax(U[:,1])
 assert U[j,1]>1 and U[450,1]<0
 prior=interval(np.vstack([u,U[j]-envelope(d)[j]*e0,-increments-1e6*e0,increments-EPS*1e6*e0]))
 def margin(z):
    allowed=(1+EPS)*np.sqrt(t[z]**2-(t[z]-(660+d/2))**2)-t[z]
    age=U[z,0]+np.min(U[z,1,None]*prior,axis=-1)
    return age-allowed*1e6
 ids=np.arange(830,961)
 # Only include intervals cleared for all remaining c.
 clear=ids[margin(ids)>0]
 a=interval(np.vstack((u,X[clear]))) if len(clear) else interval([u])
 l,h=max(a[0],prior[0]),min(a[1],prior[1])
 mean_ok=np.all(margin(np.arange(880,961))>0)
 m=interval(np.vstack((u,X[I].mean(0)))) if mean_ok else np.array([-np.inf,np.inf])
 two=X[[864,903]]
 lam=two[0,1]/(two[0,1]-two[1,1])
 witness=np.array([1-lam,lam])@two[:,0]
 fixed=np.array([1.,.046])
 # Also enforce the original last 81 samples only for a common-width comparison.
 last=interval(np.vstack((u,X[I]))) if mean_ok else np.array([-np.inf,np.inf])
 return dict(prefixT=j,cap=2*B,firstraw=u[0],first=u@fixed,secondraw=X[I,0].mean(),second=X[I].mean(0)@fixed,secondPeak=max(X[I]@fixed),firstH=u[1],secondH=X[I,1].mean(),cMin=prior[0],cMax=prior[1],nClear=len(clear),meanClear=mean_ok,meanL=m[0],meanU=m[1],allL=l,allU=h,lateL=last[0],lateU=last[1],intercept864=two[0,0],slope864=two[0,1],intercept903=two[1,0],slope903=two[1,1],wt903=lam,witness=witness,witnessOK=(0<=lam<=1 and np.all(margin(np.array([864,903]))>0)))
def metrics(q,d,dt):
 a,rest=read(refpath(q,dt))
 z,r=read(moving(q,d,dt))
 U=proj(a,z);Y=U@[1,.046]
 mean=U[I].mean(0)
 halfrow=half(d,U)
 G=np.zeros(len(t))
 for center,w in [(240,1),(450,-2),(660,1)]:
    s=np.clip(.5+(t-center)/d,0,1)
    G+=w*30*s*s*(1-s)**2/d
 def F(y):
    b=0
    for center,w in [(240,1),(450,-2),(660,1)]:
        s=np.clip(.5+(y-center)/d,0,1)
        b+=w*s**3*(10-15*s+6*s*s)
    return b
 for j in [1,0,2]:
    overlap=CubicSpline(rest[:,j,6],np.arange(len(rest)),extrapolate=False)(r[:,j,6])-t
    x=trend(r[:,j,3]/c,r[:,j,6])
    b=EPS*.5*(F(t-x)-F(t+x))
    for span in ([45,21,65] if j==1 else [45]):
        v=savgol_filter(x,span,4,deriv=1)
        Q=1e6*integ(np.c_[-EPS*x*G,-.5*v*v],axis=0,initial=0)
        V=Q[I].mean(0)
        A=1e6*integ((1+b)*np.sqrt(1-v*v)-1,initial=0)
        unit=V.sum();joint=V@qk(q,j);fixed=Y[I].mean()
        rows=[s*(mean-unit*e0)-.01*unit*e0 for s in [-1,1]]
        p=interval(rows)
        g=interval(rows+[s*(mean-joint*e0)-.01*joint*e0 for s in [-1,1]])
        slope=lambda y:np.polyfit(t[I],y[I],1)[0]
        yield dict(q=q,d=d,dt=dt,R=[28,36,42][j],span=span,raw=mean[0],fixed=fixed,overlap=1e6*overlap[I].mean(),B=V[0],K=V[1],unit=unit,joint=joint,unitPct=100*(fixed/unit-1),jointPct=100*(fixed/joint-1),exact=A[I].mean(),exactPct=100*(fixed/A[I].mean()-1),unitL=p[0],unitU=p[1],jointL=g[0],jointU=g[1],velocity=np.max(abs(v)),x450=x[450],x960=x[-1],vLate=slope(x),rateRaw=slope(U[:,0]),rateFixed=slope(Y),rateUnit=slope(Q.sum(1)),pre=Y[450],post=fixed-Y[450],prePath=Q[450].sum(),postPath=unit-Q[450].sum(),**halfrow)
def main():
 rows=[]
 for dt in [.02,.01]:
    for d in [60,80,100,120,140,160,200]:
        for q in 'lmp':
            if dt==.01 and (q,d) not in [('m',80),('m',120),('m',200),('l',60),('l',200)]:continue
            if not all(Path(p).is_file() for f in [moving(q,d,dt),refpath(q,dt)] for p in pair(f)):continue
            rows.extend(metrics(q,d,dt))
 primary=[r for r in rows if r['R']==36 and r['span']==45]
 for f,table in [('all.csv',rows),('main.csv',primary)]:
    with open(f,'w') as fp:
        w=csv.DictWriter(fp,fieldnames=rows[0]);w.writeheader();w.writerows(table)
 print('profile width dt raw corrected unit unit% joint% first second secondPeak ceilingDiff meanL meanU allL allU witness valid nCleared')
 for r in primary:
    print(r['q'],r['d'],r['dt'],*(f'{r[k]:.6f}' for k in ('raw','fixed','unit','unitPct','jointPct','first','second','secondPeak')),round(r['fixed']-r['cap'],5),*(f'{r[k]:.6f}' for k in ('meanL','meanU','allL','allU','witness')),r['witnessOK'],r['nClear'])
 print('pooled profile count, unit, joint, first + mean second, first + all T>=880, first + all cleared T>=830')
 for d in sorted(set(r['d'] for r in primary)):
    rr=[r for r in primary if r['d']==d and r['dt']==.02]
    print(d,len(rr),*[np.round([max(r[k+'L'] for r in rr),min(r[k+'U'] for r in rr)],6) for k in ('unit','joint','mean','late','all')])
 for r in primary:
    if r['dt']!=.01:continue
    o,=[s for s in primary if s['q']==r['q'] and s['d']==r['d'] and s['dt']==.02]
    print('dt change',r['q'],r['d'],*[f'{r[k]-o[k]:.6g}' for k in ('fixed','unit','unitPct','jointPct','pre','post','first','second','witness')])
if __name__=='__main__':main()
