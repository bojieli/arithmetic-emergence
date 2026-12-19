import sys, numpy as np, csv
from pathlib import Path
from importlib.util import spec_from_file_location,module_from_spec
sys.path.insert(0,'../../round855/motion')
def imp(name,path):
    spec=spec_from_file_location(name,path)
    mod=module_from_spec(spec);spec.loader.exec_module(mod)
    return mod
S=imp('motion','../../round855/motion/score.py')
L=imp('local','../../round839/local/score.py')
t=S.t
keys=[('0','0'),('.25','0')]+[(m,g)for m in ['.40','.48']for g in ['0','.0003','-.0003']]
write=S.vol.write
def get(m,g):
    base=Path('../../round847/volume' if g=='0' else '../../round855/motion')/S.prefix(m,g)
    a=np.loadtxt(str(base)+'.txt')
    b=S.open_bank(str(base)+'.npy')
    assert a.shape==(241,148) and b.shape==(241,125,721)
    return a,b
def payload(m,g):
    a,b=get(m,g)
    y=L.track(b,t,24)
    assert np.max(abs(y[:,0]))<155
    assert np.max(abs(y[:,1:]-S.vol.sample(b,y[:,0])))<1e-10
    return {'axis':(a[:,1],a[:,2:127]),'K55':(a[:,138],S.vol.sample(b,a[:,138])),'R24':(y[:,0],y[:,1:])}
def simple(x,p,tt,lo):
    use=(tt>=lo)&(tt<=240-lo)
    if sum(use)<10:return None
    q=(tt[use]-120)/100
    v,w=np.polyfit(q,np.column_stack([x[use],p[use]]),1)[0]/100
    B=np.column_stack([np.ones_like(q),q,q*q])
    H=np.column_stack([np.sin(200*w*q),np.cos(200*w*q)])
    M=np.column_stack([B,H,H*q[:,None]])
    Y=np.column_stack([x[use],p[use]])
    cf=lambda m:np.linalg.lstsq(m,Y,rcond=None)[0][2]/10000
    a,c=cf(M);a0,c0=cf(B)
    return dict(v=v,w=w,a=2*a,c=c,a0=2*a0,c0=c0)
def measures(hist,mode,lo):
    r,z,b,d=[hist[k,g]for k,g in [('0','0'),(mode,'0'),(mode,'.0003'),(mode,'-.0003')]]
    v=z['v'];w=r['w'];rho=np.sqrt(1-(v/S.U)**2)
    da=lambda name:(b[name]-d[name])/.0006
    ap=v*v-S.U*S.U
    cp=w*v*rho
    acc=da('a')/ap-1;phase=da('c')/cp-1
    return dict(k=mode,lo=lo,v=v,rate=z['w']/w,rateErr=z['w']/w-rho,accErr=acc,plainErr=da('a0')/ap-1,phaseErr=phase,plainPhase=da('c0')/cp-1,passA=int(abs(acc)<.02),passC=int(abs(phase)<.05))
def dense():
    trajectories={key:payload(*key)for key in keys}
    ref={}
    diag=[];responses=[];plane=[];rates=[]
    for tracker in ['axis','K55','R24']:
        ts={k:S.series(*ys[tracker])for k,ys in trajectories.items()}
        for key,ys in trajectories.items():
            x,y=ys[tracker]
            q=L.ticks(y)[:,1]
            assert np.max(abs(L.ticks(y[:81])[:,1]-q[:81]))<1e-8
            ref[key,tracker]=(x,ts[key][2],q)
            if tracker=='R24':
                err=lambda p:max(abs(x-ys[p][0]))
                diag.append(dict(k=key[0],g=key[1],axisErr=err('axis'),K55Err=err('K55'),end=x[-1],minFit=min(ts[key][4][:,0])))
        for lo in S.windows:
            reg={k:S.regress(y,lo) for k,y in ts.items()}
            online={k:simple(x,ref[k,tracker][2],t,lo)for k,(x,*_)in ts.items()}
            for k in ['.25','.40','.48']:
                w=reg[k,'0'];r=reg['0','0']
                rho=np.sqrt(1-(w['v']/S.U)**2)
                causal=w['wc']/r['wc'];learned=online[k,'0']['w']/online['0','0']['w']
                rates.append(dict(tr=tracker,k=k,lo=lo,v=w['v'],causal=causal,learned=learned,nominal=rho,cErr=causal-rho,lErr=learned-rho))
            for k in ['.40','.48']:
                R=S.metrics(reg['0','0'],reg[k,'0'],reg[k,'.0003'],reg[k,'-.0003'])
                responses.append(dict(tr=tracker,k=k,lo=lo,**R))
                plane.append(dict(tr=tracker,**measures(online,k,lo)))
    write('dense.csv',diag);write('responses.csv',responses);write('plane.csv',plane);write('rates.csv',rates)
    return ref
def masks():
    rng=np.random.default_rng(839)
    for end in (200,240):
        for rep in range(100):
            ids=np.unique(np.minimum(np.r_[0,np.cumsum(rng.integers(1,6,end))],end))
            yield end,rep,ids
def irregular(ref):
    data={key:get(*key)[1]for key in keys}
    events=[];irreg=[];stats=[]
    for end,rep,tt in masks():
        j=tt.searchsorted(40)
        reg={lo:{}for lo in S.windows}
        for key,b in data.items():
            z=L.track(b,tt,24)
            q=L.ticks(z[:,1:])[:,1]
            assert max(abs(z[:,0]))<155
            u=q[j:]-q[j]
            for tr in ['axis','K55','R24']:
                x,p,learn=ref[key,tr]
                v=p[tt[j:]]-p[tt[j]]
                pe=abs(z[:,0]-x[tt])
                diff=u-v
                events.append(dict(k=key[0],g=key[1],tr=tr,end=end,rep=rep,err=diff[-1],peak=max(abs(diff)),pos=max(pe),lastPos=pe[-1],
                      slip=int(max(abs(diff))>=np.pi),endSlip=int(abs(diff[-1])>=np.pi),wrong=int(np.floor(u[-1]/(2*np.pi))!=np.floor(v[-1]/(2*np.pi)))))
            if end==240:
                for lo in S.windows:reg[lo][key]=simple(z[:,0],q,tt,lo)
        if end==240:
            for k in ['.40','.48']:
                for lo in S.windows:irreg.append(dict(rep=rep,**measures(reg[lo],k,lo)))
    write('masks.csv',irreg);write('errors.csv',events)
if __name__=='__main__':irregular(dense())
