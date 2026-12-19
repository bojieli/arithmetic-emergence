from evaluate import t,d,r,w,field
from pathlib import Path
from scipy.integrate import cumulative_trapezoid
import csv,sys,numpy as np,hashlib
from empirical import keys,root,timing as prior,angles,J,shells
D=260
out=Path('.' if D==260 else 'far')
def read(name):return np.load(out/'data'/(name+'.npz'))
norm=lambda x:np.sqrt(np.mean(abs(x)**2))
models={}
for row in csv.DictReader(open(out/'predictions.csv')):
 path=Path(row['file'])
 assert hashlib.sha256(path.read_bytes()).hexdigest()==row['sha256']
 models[path.stem]=np.load(path)
ref=read('a_0_0_rest_2_0.05_1100')
uni=read(f'b_{D}_0_flat_2_0.05_1100')
summary=open(out/'summary.txt','w')
log=lambda *a:print(*a,file=summary)
rates=open(out/'timing.csv','w')
c=csv.writer(rates);c.writerow('name j R measured uniform moving incoming kin raw calibrated forecast error'.split())
base=models['baseline']['baseline']
results=[]
sel=np.isin(r,[80,88,96])
slope=lambda x:x[t]@d
I=slope(ref['phi'])
uniform=slope(uni['phi']-ref['phi'])/I
checkerrors=[]
for k,amp in keys.items():
 timing=[];pred=[];shapes=[];quad=[];angle=[];vel=[];nc=[]
 for j in [0,1,2,-2,-1]:
    tag=f'b_{D}_{j}_{k}_2_0.05_1100'
    a=read(tag)
    meas=slope(a['phi']-ref['phi'])/I
    model=models[f'amp_{amp}_102_{j%5}']
    pred.append(model['net'])
    def one(N,l):
        g=field(a,0,N,l)[:,sel];u=field(uni,0,N,l)[:,sel]
        v=a['v'][t];K=w@((np.sqrt(1-v*v)-1)[:,None]*(1+g))
        score=1e6*(meas-uniform-w@(g-u)-K)
        return score,w@g,w@u,K
    y,G,U,K=one(64,1)
    timing.append(y);vel.append(max(abs(a['v'])))
    nc.append([one(32,1)[0]-y,one(64,2)[0]-y])
    for i,R in enumerate([80,88,96]):
        c.writerow([k,j,R,meas*1e6,uniform*1e6,U[i]*1e6,G[i]*1e6,K[i]*1e6,(meas-G[i]-K[i])*1e6,y[i],pred[-1][i],y[i]-pred[-1][i]])
        def ind(f):
            z=lambda l:(R+l)*f[f'm0_64_{l}'][:,(R-52)//4]
            return (8*z(1)-8*z(-1)-z(2)+z(-2))/12
        poly=lambda v:np.polyfit(t,v,1)[0]
        direct=1e6*(poly(a['phi'][t]-uni['phi'][t])/poly(ref['phi'][t])-poly(cumulative_trapezoid(ind(a)-ind(uni),t,initial=0)))
        checkerrors.append(abs(direct-y[i]))
    if not (out/'data'/('w_'+tag+'.npz')).exists():continue
    q=read('w_'+tag)
    z=model['s'][q['t']]
    shapes.append(q['boost_64_2']/q['boost_64_0'])
    quad.append(z[:,:,1]/z[:,:,0])
    angle.append(norm(shapes[-1]-q['boost_32_2']/q['boost_32_0']))
 y=np.array(timing)
 log(k,'vmax',max(vel),'shell numerical max ppm',np.max(np.abs(nc)))
 for kind in [102,140,'empirical']:
    if kind=='empirical':p=models[k]['net']
    else:p=np.array([models[f'amp_{amp}_{kind}_{j%5}']['net'] for j in J])
    for i,R in enumerate(shells):
        a=y[:,i];b=p[:,i];e=a-b
        log(kind,R,'means obs pred, SD obs pred, mean error, centered RMSE',*np.round([a.mean(),b.mean(),a.std(),b.std(),e.mean(),e.std()],8))
        if R==88:log('pass',abs(e.mean())<.25,e.std()<max(.025,.1*a.std()),'obs',np.round(a,6),'pred',np.round(b,6))
 if len(shapes)!=5:continue
 a=np.array(shapes)
 z0=angles('cut')
 for kind in [102,140,'empirical']:
    if kind=='empirical':b=models[k]['angle']
    else:
        z=np.array([models[f'amp_{amp}_{kind}_{j%5}']['s'][q['t']] for j in J])
        b=z[:,:,:,1]/z[:,:,:,0]
    for idx in [slice(2),2]:
        Y=a[:,:,idx];P=b[:,:,idx];Z=z0[:,:,idx]
        err=norm(Y-P)/norm(P)
        def harm(z,l):return np.fft.fft(z,axis=0)[l]/5
        rel=lambda l:norm(harm(Y-P,l))/norm(harm(Y,l))
        log(kind,idx,'err m1 m2',*np.round([err,rel(1),rel(2)],8),'angular max',max(angle),'pass',err<.02 and rel(2)<.05)
        log('diff from a0 RMS, error rel to diff, relative m1 error',norm(Y-Z),norm(Y-P)/norm(Y-Z),norm(harm(Y-P,1))/norm(harm(Y-Z,1)))
        if kind!='empirical':
            src=Path('../../round540/tide') if kind==102 else Path('../tide')
            zbase=np.array([np.load(src/(f'taper_102_{j}.npz' if kind==102 else f'amp_0.0_140_{j}.npz'))['s'][q['t']] for j in range(5)])
            Zp=(zbase[:,:,:,1]/zbase[:,:,:,0])[:,:,idx]
            dy=Y-Z;dp=P-Zp
            log('matched difference relative error',norm(dy-dp)/norm(dy),'m1', norm(harm(dy-dp,1))/norm(harm(dy,1)))
log('independent max numerical discrepancy ppm',max(checkerrors))
for filename in ['a_0_0_rest_2_0.05_1100','b_260_0_flat_2_0.05_1100']:
 a=read(filename);p=np.load(root/'data'/(filename+'.npz'))
 log('ref identical',filename,all(np.array_equal(a[key],p[key]) for key in a.files))
