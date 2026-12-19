from evaluate import t,d,r,w,field
from pathlib import Path
from scipy.integrate import cumulative_trapezoid
import csv,numpy as np,hashlib
data=Path('data')
def read(name):return np.load(data/(name+'.npz'))
rms=lambda x:np.sqrt(np.mean(abs(x)**2))
models=[]
for row in csv.DictReader(open('predictions.csv')):
 path=Path(row['file'])
 assert hashlib.sha256(path.read_bytes()).hexdigest()==row['sha256']
 models.append(np.load(path))
ref=read('a_0_0_rest_2_0.05_1100')
uni=read('b_260_0_flat_2_0.05_1100')
sel=np.isin(r,[80,88,96])
slope=lambda x:x[t]@d
I=slope(ref['phi'])
def score(a,N=64,l=1,fixed=False):
 g=field(a,0,N,l)[:,sel];u=field(uni,0,N,l)[:,sel]
 v=a['v'][t];K=w@((np.sqrt(1-v*v)-1)[:,None]*(1+g))
 meas=slope(a['fixed' if fixed else 'phi']-uni['phi'])/I
 return 1e6*(meas-w@(g-u)-(0 if fixed else K)),1e6*K
J=[0,1,2,-2,-1]
tag=lambda j,k='opp':f'b_260_{j}_{k}_2_0.05_1100'
ys=[];ps=[];fs=[];ang=[];traj=[];vs=[];nc=[]
with open('timing.csv','w') as f:
 c=csv.writer(f);c.writerow('j R centered fixed forecast kinetic xend xmax vmax phase_move'.split())
 for j,m in zip(J,models):
    a=read(tag(j));y,k=score(a)
    ys.append(y);ps.append(m['net'])
    if (data/('fixed_'+tag(j)+'.npz')).exists():
        b=read('fixed_'+tag(j));assert np.all(b['phi']==a['phi'])
        fixed=score(b,fixed=True)[0];fs.append(fixed)
    else:fixed=[None]*3
    for i,R in enumerate([80,88,96]):
        c.writerow([j,R,y[i],fixed[i],ps[-1][i],k[i],a['x'][-1],max(abs(a['x'])),max(abs(a['v'])),1e6*slope(a['phi']-a['fixed'])/I])
    nc.extend([score(a,32)[0]-y,score(a,64,2)[0]-y])
    traj.append([a['x'],m['x']]);vs.append([a['v'],m['v']])
    if (data/('w_'+tag(j)+'.npz')).exists():ang.append(read('w_'+tag(j)))
summary=open('summary.txt','w')
log=lambda *a:print(*a,file=summary)
def prior(path,key):
 rows=csv.DictReader(open(Path(path)/'compact/timing.csv'))
 return np.array([float(row['calibrated']) for row in rows if row['name']==key]).reshape(5,3)
z=prior('../../round540','cut');u=prior('../../round540','mirror');n=prior('../../round544','minus')
incoh=(u+n)/2
for mode,y in [('centered',ys),('fixed',fs)]:
 if len(y)!=5:continue
 y=np.array(y)
 for key,p in [('projection',np.array(ps)),('sum',z),('incoherent',incoh)]:
    e=y-p
    log(mode,key,'means, sds, error, centered rms',y.mean(0),p.mean(0),y.std(0),p.std(0),e.mean(0),e.std(0))
    log('R88',y[:,1],p[:,1],'pass',abs(e.mean(0)[1])<.25,e.std(0)[1]<.025)
 log('fraction',(y-incoh).mean(0)/(z-incoh).mean(0))
log('numeric shell controls max',np.max(abs(np.array(nc))))
for k,q in [('x',traj),('v',vs)]:
 y,p=np.array(q).transpose(1,0,2)
 log(k,'obsRMS, max, predRMS, diffRMS, rel, overlap',rms(y),np.max(abs(y)),rms(p),rms(y-p),rms(y-p)/rms(y),np.mean(y*p)/rms(y)/rms(p))
 log(k,'endpoints obs, pred',y[:,-1],p[:,-1])
a=read(tag(0));b=read(tag(0,'flip'));c=read(tag(0,'zero'))
log('reflection max x,v,score',max(abs(a['x']+b['x'])),max(abs(a['v']+b['v'])),max(abs(score(a)[0]-score(b)[0])))
log('a0 replay max',max(abs(score(c)[0]-z[0])))
if len(ang)==5:
 flip=read('w_'+tag(0,'flip'))
 for l in [1,2,3]:
    extract=lambda a,mode='fixed',N=64:a[f'{mode}_{N}_{l}']/a[f'{mode}_{N}_0']
    y=np.array([extract(a) for a in ang])
    b=np.array([extract(a,'boost') for a in ang])
    q=np.array([extract(a,'fixed',32) for a in ang])
    fields=np.array([m['s'][a['t']] for a,m in zip(ang,models)])
    p=fields[:,:,:,l]/fields[:,:,:,0]
    log('ell',l,'reflection',np.max(abs(y[0]-(-1)**l*extract(flip))),'angle',rms(y-q)/rms(y))
    for idx in [slice(2),2]:
        Y=y[:,:,idx];P=p[:,:,idx];B=b[:,:,idx]
        log(idx,'rms obs,pred, rel to pred, rel to obs, boost shift, overlap',rms(Y),rms(P),rms(Y-P)/rms(P),rms(Y-P)/rms(Y),rms(Y-B)/rms(Y),np.real(np.mean(Y*P.conj()))/rms(Y)/rms(P))
