import subprocess, numpy as np, csv
from pathlib import Path
def trajectory(tag,args):
    out=Path('data',tag+'.txt')
    out.parent.mkdir(exist_ok=True)
    with out.open('w') as f:
        subprocess.run(['./pulse',*map(str,args)],stdout=f,check=True)
    y=np.loadtxt(out)
    assert np.isfinite(y).all()
    return y
def phase(y):
    return np.unwrap(np.angle(y[:,2::3][:,:2]+1j*y[:,3::3][:,:2]),axis=0)/(2*np.pi)
def run(tag,D=60,h=.25,dt=.1,L=320,T=150,W=20,amp=.001,sig=10,replies=1,eps=1e-5,mixed=0):
    args=[D,h,dt,L,T,W,amp,sig,replies,eps,mixed]
    y=trajectory(tag,args)
    t=y[:,0]*dt
    p=phase(y)
    q=np.hypot(y[:,2],y[:,3])
    times=np.where(y[:,-1])[0]
    print(tag,'events',y[times,-1].astype(int),'max A false negative magnitude',round(-np.min(y[:times[0] if len(times) else len(y),1]),9),'min amplitude fraction',round(q.min()/q[0],5))
    if tag in ('none','below','noreply'):
        assert len(times)==(tag=='noreply')
        return
    assert np.array_equal(y[times,-1],np.tile([1,-1],replies))
    args[6]=0
    base=trajectory(tag+'_off',args)
    assert not base[:,-1].any()
    p0=phase(base)
    def obs(i,j):
        a,b,c=y[i-2:i+1,j]
        return i-1+.5*(a-c)/(a-2*b+c)
    def rd(f,i,k=0):
        return np.interp(i,y[:,0],f[:,k])
    prev=0
    for r,(j,k) in enumerate(times.reshape(-1,2)):
        b=obs(j,4);a=obs(k,1)
        def offset(f):
            return (rd(f,b,1)+rd(f,j,1)-rd(f,prev)-rd(f,a))/2
        def exact(f):
            return (rd(f,b,1)+rd(f,j,1)-rd(f,b)-rd(f,j))/2
        err=offset(p)-exact(p)
        asy=(b-prev-(a-j))*dt/2
        rate=(rd(p,a)-rd(p,prev))/((a-prev)*dt)
        nominal=asy*rate
        # δφ decomposition uses baseline phase evaluated on the same pulse event indices.
        curve=offset(p0)-exact(p0)-nominal
        delta=err-curve-nominal
        records.append([tag,r+1,D,h,dt,L,T,W,amp,sig,(b-prev)*dt,(j-b)*dt,(a-j)*dt,offset(p),exact(p),err,nominal,curve,delta,exact(p)-exact(p0),rd(p,a)-rd(p,prev),rd(p,b,1)-rd(p,prev,1)])
        prev=k
records=[]
for tag,kw in [('main',{}),('fine_t',dict(dt=.05)),('fine_x',dict(h=.125,dt=.05)),('coarse',dict(h=.5)),('large',dict(L=640)),('near',dict(D=45)),('far',dict(D=80,L=400,T=185)),('fast',dict(W=10)),('narrow',dict(W=6)),('small',dict(amp=.0005)),('high',dict(amp=.003)),('broadclock',dict(sig=16)),('uniform',dict(sig=0)),('none',dict(amp=0)),('below',dict(amp=.0002)),('noreply',dict(replies=0)),('three',dict(replies=3,L=640,T=380)),('uniform3',dict(sig=0,replies=3,L=640,T=380))]:
    run(tag,**kw)
for tag,kw in [('mixed',{}),('mixednear',dict(D=45)),('mixedfar',dict(D=80,L=400,T=185)),('mixedbroad',dict(sig=16)),('mixedfine',dict(h=.125,dt=.05))]:
    run(tag,mixed=1,**kw)
with open('events.csv' ,'w') as f:
    w=csv.writer(f)
    w.writerow('tag round D h dt L T reply_W amp clock_width flight_out delay flight_back radar true error constant_rate curve backaction offset_change A_cycles B_out_cycles'.split())
    w.writerows(records)
for row in records:
    print(row[0],row[1],*[round(x,7) for x in row[10:]])

with open('corrected.csv','w') as f:
    w=csv.writer(f)
    w.writerow('tag original correction corrected'.split())
    for row in records:
        if row[1]!=1:continue
        sig=row[9];T=2*np.pi*row[20]/.4156269377774533
        k=T/(.4156269377774533*sig**2) if sig else 0.
        corr=(np.arctan(k/2)-np.arctan(k)/2)/(4*np.pi)
        w.writerow([row[0],row[15],corr,row[15]-corr])
