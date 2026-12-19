from pathlib import Path
import os,sys,json
import numpy as np
out=Path(__file__).resolve().parent
root=out.parents[2]
os.chdir(root/'round535/order')
g={}
exec(Path('infer.py').read_text().split('rows=[]')[0],g)
g['grad']=1.
wave=g['evolve']('wave',.00625)
rng=np.random.default_rng(3535)
tests=[]
for times in [1,10]:
 for noise in [0.,1e-5]:
  for center in [0,10]:
   for i in range(60):
    a,b=rng.integers(4,13,2)*times
    t=rng.integers(120,201)
    perm=rng.permutation(3)
    frames=np.array([t-a,t,t+b])[perm]
    y=wave[frames]+rng.normal(size=(3,g['size']))*noise
    if times!=10 or noise or center or tuple(perm)!=(1,2,0):continue
    j=np.arange(625)
    x=y[:,j]
    M,G=g['operators_batch'](y,j)
    H=np.stack([-.5*x*M,-G],axis=2)
    answers=[]
    for middle in range(3):
     idx=np.roll(np.arange(3),1-middle)
     est=g['solve'](x[idx],H[idx])
     if est is not None:answers.append((middle,est))
    assert len(answers)==1 and answers[0][0]==0
    trace=y.reshape(3,20,5,5,5,5)[:,:,:,0,0,0].reshape(3,100)-1
    tests.append((i,frames,trace,answers[0][1]))
    print(i,frames/80,answers,np.argmax(trace,axis=1))
i,frames,trace,answer=tests[0]
case={'trial':i,'t':frames/80,'waves':trace,'solve':answer}
os.chdir(root/'round740/covariant')
s={}
exec(Path('score.py').read_text().split('def run')[0],s)
r,_=s['read']('r.04_2_rest')
m,_=s['read']('r.04_2_boost')
t=r[:,0]
phi=np.unwrap(np.angle(np.array([r[:,1]+1j*r[:,2],m[:,4]+1j*m[:,5]])),axis=1)
print('phases',phi[:,::256]/(2*np.pi))
rho=s['rho']
from scipy.interpolate import CubicSpline
matched=np.unwrap(np.angle(CubicSpline(t,r[:,1]+1j*r[:,2])(rho*t)))
rate=rho*(phi[1,2048]-phi[1,512])/(matched[2048]-matched[512])
assert abs(rate-.66282908)<1e-8
boost={'time':t,'cycles':phi/(2*np.pi),'measured':rate,'rho':rho,'v':s['v'],'c':s['c']}
os.chdir(root/'round1073/direct')
sys.path.insert(0,'../../round1072/tracker')
from jitter import get,record,c
t,_,_,_,v,A,rawx,use,_,_=get(947,'m')
z=np.load('high_m200_.04_960_2.npy')[:,3]
a=np.load('../../round860/memory/isolated_m200_.04_1080_2.npy')[:,1]
_,H,E=record(a,z,np.zeros(len(z)),np.arange(len(z)))
gain=(E+.046*H[:,2])*1e6
excess=gain[880:].mean()-gain[450]-5473.272976
x=np.load('paths.npz')['m960'][1]/c
err=gain-A*1e6
print('M',excess,x[450],x[-1],x.min(),x.max(),err.min(),err.max(),err[::60],gain[450],gain[-81:].mean())
assert abs(excess-65.9818)<.0001
ret={'x':x,'err':err,'excess':excess,'gain':gain}
(out/'data.json').write_text(json.dumps({'order':case,'boost':boost,'return':ret},default=lambda a:a.tolist(),separators=(',',':')))
