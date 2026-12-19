import sys
sys.path.insert(0,'../../round774/late')
from fit import *
from scipy.interpolate import CubicSpline
np.set_printoptions(precision=7,suppress=True)
coeff=np.loadtxt('coefficients.txt')
@lru_cache(None)
def load(r,tag):
 p=Path(f'../../round{r}/distances/tour_{tag}_.04_760_2.txt')
 x=np.loadtxt(p)
 return x.reshape((761,-1,3,8))
def params(r):
 row=coeff[(coeff[:,0]==r)&(coeff[:,1]==.04)][0]
 return np.r_[c*c,row[2:5]]
def scores(r,D,R,start):
 k=[28,36,42].index(R)
 i=load(r,'iso')[:,0,k,:]
 pair=load(r,f'pair{D}')[:,:,k,:]
 t=i[:,0]
 y=pair[:,0,3]-pair[:,1,3]
 phi=pair[:,:,6].mean(1)
 assess=reg(t,[i[:,6],phi],start,760,'p2')
 a,v,err=assess(y)
 def wmean(z):return np.polyfit(t[start:],integral(z)[start:],1)[0]
 def en(z):return assess(integral(integral(z)))[0]
 dc=1/(D-y)
 ms=1/wmean(dc)
 amp=a/(2*en(dc*dc))
 age=CubicSpline(i[:,6],t,extrapolate=False)(phi)
 slow=1-np.polyfit(t[start:],age[start:],1)[0]
 raw=1-np.polyfit(t[start:],phi[start:],1)[0]/np.polyfit(t[start:],i[start:,6],1)[0]
 scalar=wmean(i[:,7]-pair[:,:,7].mean(1))
 assert np.all(np.isfinite(age))
 return D,a*1e6,ms,amp/(c**3*q),amp/(slow*ms*c*c),amp/(raw*ms*c*c),amp/(scalar*ms*c*c),slow*ms/(c*q),raw*ms/(c*q),scalar*ms/(c*q),err,v
def run(R,start):
 data={r:np.array([scores(r,D,R,start) for D in range(200,321,20)]) for r in [769,771,770] if len(list(Path(f"../../round{r}/distances").glob("tour_*_.04_760_2.txt")))==8}
 for r,v in data.items():
    s=v[:,3:7]
    base=data[769][:,3:7]
    ratio=s/base
    pred=params(r)/params(769)
    void,age,raw,scalar=ratio.T
    def grad(v):
       d,w,x,z=v[:,2],v[:,7],v[:,3],v[:,1]
       return -(z[1:]+z[:-1])*1e-6/(4*c*c)*np.diff(d)/np.diff(w*c*q/d)
    gradR=grad(v)/grad(data[769])
    rms=lambda array:np.sqrt(np.mean(array**2,axis=0))
    print('R,start,round',R,start,r,'mean A S_age S_raw S_scalar',s.mean(0),'RMS a vs [fixed acoustic coherent separate]',rms(s[:,0,None]/(params(r)/c**2)-1))
    if r==769:continue
    if R==36 and start==560:
        print('D aMicro Dmean inferredB fixed age raw scalar proxies age raw scalar residual v\n',v)
        print('ratio to 769\n',ratio,'gradientRatio',gradR)
    print('relative inferredB mean',ratio.mean(0),'sd',ratio.std(axis=0),'mean grad',gradR.mean(),'sd grad',gradR.std(),'pred',pred)
    print('RMS fractional errors by fixed acoustic coherent separate rawAcc',rms(void[:,None]/pred-1),'age',rms(age[:,None]/pred-1),'gradient',rms(gradR[:,None]/pred-1))
    print('raw fixed D ratio mean',np.mean(v[:,1]/data[769][:,1]))
if __name__=='__main__':
 for R in [36,28,42]:
    for start in [560,600]:run(R,start)
