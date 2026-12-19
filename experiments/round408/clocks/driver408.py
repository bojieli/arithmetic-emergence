# R408 driver. usage: python3 driver408.py <queuefile> ; env CUDA_VISIBLE_DEVICES set by caller.
# queue lines:  "cell sp N L dt amp T"   -> speed-matched cell (rest + v=.31 + v=.22)
#               "verify sp N L dt amp T k refdat"  -> replay a stored trajectory, compare all columns
#               "cell1 ..." same as cell but only one speed given after: "cell sp N L dt amp T v"
# A cell is skipped if cell_<tag>.done exists. The queue file is re-read after every cell, so lines can be added/edited live.
import sys,os,json,time,math,subprocess as sp
import numpy as np
from pathlib import Path
qf=Path(sys.argv[1]);here=Path(__file__).resolve().parent if '__file__' in globals() else Path('.')
kt=json.loads(Path('ktable.json').read_text())
TOL=1e-4
def tag(sp_,N,L,dt,a,T):return f'n{N}_L{L}_s{sp_}_a{int(round(a*10))}_dt{int(round(dt*1000))}_T{T}'
def guess(sp_,N,L,dt,a,v):
    c=[r for r in kt if r['sp']==sp_ and abs(r['a']-a)<1e-9 and r['target']==v and abs(r['v']-v)<3e-4]
    if not c:c=[r for r in kt if r['sp']==sp_ and r['target']==v and abs(r['v']-v)<3e-4]
    c.sort(key=lambda r:abs(math.log(N/r['N']))+abs(math.log(L/r['L']))+0.5*abs(math.log(dt/r['dt'])))
    return c[0]['k']
def run(binname,args,out):
    t0=time.time()
    with open(out+'.tmp','w') as f:sp.run(['./'+binname,*map(str,args)],stdout=f,check=True)
    z=np.loadtxt(out+'.tmp')
    assert z.shape==(int(round(args[3]))+1,122) and np.isfinite(z).all(),z.shape
    Path(out+'.tmp').rename(out+'.dat')
    return z,time.time()-t0
def cell(sp_,N,L,dt,a,T,targets=(.31,.22)):
    tg=tag(sp_,N,L,dt,a,T);bn=f'w_s{sp_}_L{L}'
    if Path(f'cell_{tg}.done').exists():return
    half=T//2
    def one(v,j,k):
        name=f'{tg}_v{round(100*v)}_{j}'
        args=[N,20,dt,T,1,1,0,a,a*a,.5,25,0,k,1]
        if Path(name+'.json').exists():
            m=json.loads(Path(name+'.json').read_text());return m['speed'],m['delta']
        z,sec=run(bn,args,name)
        speed=np.polyfit(z[half:,0],z[half:,82],1)[0];delta=max(abs(z[:,83]))
        Path(name+'.json').write_text(json.dumps(dict(args=args,target=v,speed=speed,delta=delta,L=L,sec=sec,binary=bn,T=T)))
        print(name,'k',k,'speed',speed,'delta',delta,'sec',round(sec),flush=True)
        kt.append(dict(sp=sp_,a=a,target=v,N=N,L=L,dt=dt,k=k,v=speed))
        return speed,delta
    one(0,0,0)
    for v in targets:
        hist=[]
        for j in range(8):
            if j==0:k=guess(sp_,N,L,dt,a,v)
            elif j==1:
                (x,u)=hist[-1];k=x+(v-u)*1.13*x/u
            else:
                (x,u),(y,w)=hist[-2:]
                if abs(w-u)<1e-9:break
                k=y+(v-w)*(y-x)/(w-u)
            if abs(k)>.25:break
            speed,delta=one(v,j,k)
            hist.append((k,speed))
            if abs(speed-v)<TOL or delta>1e-4:break
    Path(f'cell_{tg}.done').write_text('done')
def verify(sp_,N,L,dt,a,T,k,ref):
    tg=f'verify_{tag(sp_,N,L,dt,a,T)}_k{k}'
    if Path(tg+'.txt').exists():return
    args=[N,20,dt,T,1,1,0,a,a*a,.5,25,0,k,1]
    z,sec=run(f'w_s{sp_}_L{L}',args,tg)
    r=np.loadtxt(ref)
    n=min(len(r),len(z));m=r.shape[1]
    d=abs(z[:n,:m]-r[:n]).max()
    Path(tg+'.txt').write_text(f'ref {ref} rows {n} cols {m} maxabsdiff {d} sec {sec}\n')
    print('VERIFY',tg,d,flush=True)
while True:
    todo=None
    for line in qf.read_text().splitlines():
        w=line.split()
        if not w or w[0].startswith('#'):continue
        if w[0]=='cell':
            sp_,N,L=int(w[1]),int(w[2]),int(w[3]);dt,a=float(w[4]),float(w[5]);T=int(w[6])
            if not Path(f'cell_{tag(sp_,N,L,dt,a,T)}.done').exists():todo=('cell',sp_,N,L,dt,a,T,tuple(float(x) for x in w[7:]) or (.31,.22));break
        elif w[0]=='verify':
            sp_,N,L=int(w[1]),int(w[2]),int(w[3]);dt,a=float(w[4]),float(w[5]);T=int(w[6]);k=float(w[7])
            if not Path(f'verify_{tag(sp_,N,L,dt,a,T)}_k{k}.txt').exists():todo=('verify',sp_,N,L,dt,a,T,k,w[8]);break
    if todo is None:
        time.sleep(30);continue
    try:
        if todo[0]=='cell':cell(*todo[1:])
        else:verify(*todo[1:])
    except Exception as e:
        print('FAILED',todo,repr(e),flush=True)
        # mark failed cells so the queue moves on
        if todo[0]=='cell':Path(f'cell_{tag(*todo[1:7])}.done').write_text('FAILED '+repr(e))
        else:Path(f'verify_{tag(*todo[1:7])}_k{todo[7]}.txt').write_text('FAILED '+repr(e))
