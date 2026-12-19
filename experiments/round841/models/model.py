import sys,csv,numpy as np
sys.path.insert(0,'../../round796/causal')
from run import *
from scipy.optimize import least_squares
U=.713625356
laws={'sqrt':(lambda x:np.sqrt(1-x),lambda r:1-r*r),
      'linear':(lambda x:1-x/2,lambda r:2*(1-r)),
      'fourth':(lambda x:1-x/2-x*x/8,lambda r:-2+np.sqrt(12-8*r)),
      'exp':(lambda x:np.exp(-x/2),lambda r:-2*np.log(r)),
      'reciprocal':(lambda x:1/(1+x/2),lambda r:2*(1/r-1))}
def save(name,rows):
    with open(name+'.csv','w') as fp:
        w=csv.DictWriter(fp,fieldnames=rows[0].keys());w.writeheader();w.writerows(rows)
def folder(tag,mode):
    if mode in ['.18','.32']:return Path('../../round823/kicks')/tag
    return Path('../../round806/finest') if tag=='weak' else Path('../../round813/transfer')/tag
def path(tag,mode):return folder(tag,mode)/f'balanced_{mode}_.02_0_240.txt'
@lru_cache(None)
def trace(f):
    a=np.loadtxt(f)
    z=a[:,2:127]@V
    p=run(z,24)[0]
    sos=butter(4,np.array([.23,.55])/np.pi,btype='bandpass',output='sos')
    h=phase(hilbert(sosfiltfilt(sos,np.pad(z,((96,96),(0,0)),mode='reflect'),axis=0),axis=0)[96:-96])
    q=phase(a[:,2:127].reshape(-1,25,5)@(np.exp(4j*np.pi*np.arange(5)/5)/5))
    return a,dict(causal=p,hilbert=h,raw=q)
def measurement(f,rest,lo,hi,clock='causal',tracker='primary'):
    a,sig=trace(f);b,rs=trace(rest)
    mid=np.r_[.5*(a[:-1,130]+a[1:,130]),np.nan]
    pos=dict(primary=a[:,1],charge=a[:,127],mass=a[:,133],mid=mid)[tracker]
    assert np.isfinite(pos[lo:hi+1]).all()
    def rate(v):return np.polyfit(a[lo:hi+1,0],v[lo:hi+1],1)[0]
    w=rate(rs[clock])
    return rate(pos),rate(sig[clock])/w,w
def records(lo=40,hi=200,clock='causal',tracker='primary'):
    ordered=[(tag,m)for m in ['.50','.30','.18','.32']for tag in ['weak','mixed','pure']]
    out=[]
    for tag,m in ordered:
        v,r,w=measurement(path(tag,m),path(tag,'0'),lo,hi,clock,tracker)
        out.append(dict(tag=tag,mode=m,v=v,r=r,w=w,x=(v/U)**2))
    return out
def fit(rows,name,typ):
    F,inv=laws[name]
    x,r=np.array([[z['x'],z['r']]for z in rows[:6]]).T
    if typ=='free':return 1.,0.
    if typ=='anchor':return inv(r[0])/x[0],0.
    if typ=='boost':return least_squares(lambda b:F(x*b[0])-r,[1.],xtol=1e-13,gtol=1e-14).x[0],0.
    return tuple(least_squares(lambda b:F(x*b[0]+x*x*b[1])-r,[1.,0.],xtol=1e-13,gtol=1e-14).x)
def forecast():
    out=[]
    for clock in ['causal','hilbert']:
        records0=records(clock=clock)
        w=records0[0]['w']
        k=np.array([.18,.32]);v=np.array([records0[i]['v']for i in [6,9]])
        B,A=np.polyfit(k*k,(k/v)**2,1)
        print(clock,'v(k)=k/sqrt(A+B k²)',A,B,'rest',w)
        for law in laws:
            a,b=fit(records0,law,'anchor')
            print(clock,law,'a',a)
        for k in [.10,.25,.40,.48]:
            for source,v in [('empirical',k/np.sqrt(A+B*k*k)),('weak',U**2*k/np.sqrt(w*w+(U*k)**2))]:
                x=(v/U)**2
                row=dict(clock=clock,k=k,source=source,v=v)
                for law,(F,_) in laws.items():
                    for typ in ['anchor','free','boost','two']:
                        a,b=fit(records0,law,typ)
                        row[law+'_'+typ]=F(x*a+b*x*x)
                out.append(row)
                print(clock,k,source,*[f'{row[q]:.8f}' for q in ['v','sqrt_anchor','sqrt_free','linear_anchor','fourth_anchor','exp_anchor','reciprocal_anchor']])
    save('forecast',out)
if __name__=='__main__':forecast()
