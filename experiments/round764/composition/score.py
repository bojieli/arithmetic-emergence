import numpy as np
from pathlib import Path
from init import c
Q=np.array([.8879636367810232,1.4458425181119008]) # opposite source for receivers M,W
ratio=Q[1]/Q[0]
t=np.arange(441)
def read(law,tag,h,R=36,dr=2):
 a=np.loadtxt(f'{law}_{tag}_{h}_440_{dr}.txt')
 assert np.isfinite(a).all() and a.shape==(2646,10)
 y=a[a[:,2]==R].reshape(441,2,10)
 assert np.all(y[:,:,0]==t[:,None]) and abs(y[0,:,7]).max()<1e-13
 return y
def slope(a):return np.polyfit(t[390:],a[390:,:,6],1)[0]
def hit(h):
 x=(h[:-2]>.1)&(h[1:-1]>.1)&(h[2:]>.1)
 return np.where(x.any(0),x.argmax(0),np.nan)
def drift(pair,alone):
 return ((pair[-1,:,3]-pair[0,:,3])-(alone[-1,:,3]-alone[0,:,3]))*[1,-1]
def compare(law,h,D,R,dr=2):
 pair,m,w=[read(law,f'{tag}{D}',h,R,dr) for tag in ('mw','m','w')]
 single=np.stack([m[:,0],w[:,1]],axis=1)
 probe=np.stack([w[:,0],m[:,1]],axis=1)
 assert np.max(abs(pair[0]-single[0]))<1e-12
 assert abs(probe[0,:,7:]).max()==0
 H=-probe[:,:,7]
 G=single[:,:,7]-pair[:,:,7]
 S=c*Q/D
 tau=440-D/c
 point=.5*tau*tau*c**3*Q/D**2
 kick=c*c*Q*tau/D
 def integ(a):return (a[1:].sum(0)+a[:-1].sum(0))*.5
 ramp=integ(H)*c+integ((440-t[:,None])*H)*c*c/D
 deriv=integ((440-t[:,None])*probe[:,:,9])*c*c*[-1,1]
 X=drift(pair,single)
 shift=slope(pair)/slope(single)-1
 norm=np.minimum((pair[:,:,5]/pair[0,:,5]).min(0),(single[:,:,5]/single[0,:,5]).min(0))
 obs=H[390:].mean(0);field=G[390:].mean(0)
 def good(a,s,d):return np.all(abs(a/s-1)<d)
 def rat(a):return a[1]/a[0]
 def show(name,a):print(name,*['%.9g'%v for v in [*a,rat(a)]])
 print(law,h,D,R,'receivers M W ratio_W_over_M, target',ratio)
 for name,a in [('H0',S),('Hprobe',obs),('Hpair',field),('Hpair−probe',field-obs),('Hprobe350_389',H[350:390].mean(0)),('static_only',point),('static+front',point+kick),('probe_integral',ramp),('probe_gradient',deriv),('measured_X',X),('phase_shift',shift),('phase+Hprobe',shift+obs),('norm_min',norm)]:
    show(name,a)
 obs_t=hit(H/S)
 print('arrival 10% empty',obs_t,'pair',hit(G/S))
 gates=[good(obs,S,.15),good(rat(obs),ratio,.15),np.all(field>0) and good(rat(field),ratio,.15),good(X,point+kick,.30),good(rat(X),ratio,.25),good(-shift,S,.2),good(rat(shift),ratio,.2),np.all(norm>.70)]
 print('gates',list(map(bool,gates)))
 if dr==2:
    p=Path('../../round759/zero')
    try:
        def old(tag):
            a=np.loadtxt(p/f'{law}_{tag}_{h}_440_2.txt')
            return a[a[:,2]==R].reshape(441,-1,8)
        ww=old('pair'+str(D));iso=old('iso')
        Xold=drift(ww,iso); rateold=slope(ww)/slope(iso)-1
        print('R759 WW displacement',Xold,'rate',rateold)
        print('MW/WW displacement',X/Xold,'rates',shift/rateold)
    except FileNotFoundError:print('no R759 match')
    p=Path('../../round762/emission')/f'{law}_pair{D}_{h}_440_2.txt'
    if p.exists():
        prev=-np.loadtxt(p)[:,2]
        print('R762 W versus reversed probe relative late, rms',prev[390:].mean()/obs[0],np.sqrt(np.mean((prev-H[:,0])**2))/S[0])
 return all(gates),obs_t
if __name__=='__main__':
 for law,h in [('tour','.04'),('uniform','.04'),('tour','.08')]:
    for R in (36,28,42):
        try:
            a,t0=compare(law,h,200,R)
            b,t1=compare(law,h,240,R)
        except FileNotFoundError as e:
            print('missing',e.filename)
            break
        delay=t1-t0
        print('delay',delay,'expected',40/c,'joint',a and b and np.all(abs(delay-40/c)<7))
