from evaluate import t,d,r,w,field
from pathlib import Path
from scipy.integrate import cumulative_trapezoid
import csv,sys,numpy as np,hashlib
D=int(sys.argv[1])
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
for k,f in [('mirror','full'),('cut','taper')]:
 timing=[];pred=[];shapes=[];quad=[];angle=[];vel=[];nc=[]
 for j in [0,1,2,-2,-1]:
    tag=f'b_{D}_{j}_{k}_2_0.05_1100'
    a=read(tag)
    meas=slope(a['phi']-ref['phi'])/I
    model=models[f'{f}_102_{j%5}']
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
 timing=np.array(timing);pred=np.array(pred)
 results.append((timing,pred))
 log('name',k,'vmax',max(vel),'numeric control max ppm',np.max(np.abs(nc)))
 for i,R in enumerate([80,88,96]):
    y=timing[:,i];p=pred[:,i];e=y-p
    log(R,'neutral',round(base[i],7),'measured predicted mean SD error totalRMS centeredRMS',*np.round([y.mean(),p.mean(),y.std(),p.std(),e.mean(),norm(e),e.std()],8))
    if R==88:
        log('mean pass',abs(e.mean())<.25,'center pass',e.std()<max(.025,.1*y.std()),'j obs',np.round(y,7),'j pred',np.round(p,7))
 if len(shapes)!=5:continue
 a=np.array(shapes);b=np.array(quad)
 for q in [slice(2),2]:
    y=a[:,: ,q];p=b[:,:,q];err=norm(y-p)/norm(p)
    yy=np.fft.fft(y,axis=0)[2]/5;pp=np.fft.fft(p,axis=0)[2]/5
    rel=norm(yy-pp)/norm(yy)
    log('shape',str(q),'pred RMS',norm(p),'err',err,'m2 RMS',norm(yy),'m2 err',rel,'angle',max(angle),'pass',err<.02 and rel<.05)
for i,R in enumerate([80,88,96]):
 shift=results[1][0][:,i]-results[0][0][:,i]
 model=results[1][1][:,i]-results[0][1][:,i]
 log(R,'taper effect mean observed, predicted, error',shift.mean(),model.mean(),np.mean(shift-model))
log('independent max numerical discrepancy ppm',max(checkerrors))
