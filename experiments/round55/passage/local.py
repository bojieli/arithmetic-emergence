"""Independent 45-digit causal difference stencil and first-arrival calculator."""
from run import *
from array import array
from collections import defaultdict
from functools import lru_cache
R=17;S=2*R+1;L=S**3*5
@lru_cache(None)
def F(q):
    return D('.004')*q*max(q*q,D('1e-100')).ln() if q else D(0)
def solve(d):
    path=Path(f'checkpoint{d}.bin');raw=array('d',path.read_bytes());assert len(raw)==4*L
    o=args(d,False)[1]
    def frame(t,i):
        x,y,w,r=i
        if max(abs(x),abs(y),abs(w))>R:return D(0)
        return D.from_float(raw[(t+1)*L+(((w+R)*S+y+R)*S+x+R)*5+r])
    @lru_cache(None)
    def edges(i,mode='arith'):
        x,y,w,r=i;out=[]
        for step,scale in ((1,D('.01')),(5,D('.04'))):
            if mode=='long' and step==1:continue
            for l in (step,-step):
                out.extend([((x+l,y,w,r),scale),((x,y+l,w,(r+(o+x)*l*(mode!='flat'))%5),scale),((x,y,w+l,r),scale)])
        return out
    @lru_cache(None)
    def base(t,i,mode='arith'):
        if mode=='empty':return D(0)
        if t<=0:return frame(t,i)
        z=base(t-1,i,mode)
        return D('1.96')*z-base(t-2,i,mode)+sum(c*(base(t-1,j,mode)-z) for j,c in edges(i,mode)) + (F(z) if mode!='linear' else D(0))
    # Every step propagates signed increments over all reached sites. All linear stencils remain explicit.
    def step(old,u,t):
        v=defaultdict(D)
        for i,q in old.items():v[i]-=q
        for i,q in u.items():
            if not q:continue
            z=base(t,i)
            v[i]+=D('1.96')*q+F(z+q)-F(z)
            for j,c in edges(i):v[i]-=c*q;v[j]+=c*q
        return dict(v)
    def add(p,q):
        u=defaultdict(D,p)
        for i,t in q.items():u[i]+=t
        return dict(u)
    def point(a,s):return {(a,0,0,s):D(1)}
    def line(b,k):return {(i,b,3-abs(b),k):D(1) for i in AB}
    A={};B={}
    for a in AB:
        x=point(a,0);y=step({},x,0);z=step(x,y,1)
        A[a]=(x,y,z,step(y,z,2))
    for b in AB:
        for k in range(5):
            y=line(b,k);z=step({},y,1)
            B[b,k]=(y,z,step(y,z,2))
    direct={};before=D(0);outside=D(0)
    for a in AB:
        x,y,z,u=A[a]
        for b in AB:
            scores=[]
            for k in range(5):
                p,q,r=B[b,k];m=add(y,p);n=step(x,m,1)
                for i,t in n.items():before=max(before,abs(t-z.get(i,0)-q.get(i,0)))
                residual=step(m,n,2)
                for g in (u,r):
                    for i,t in g.items():residual[i]=residual.get(i,D(0))-t
                for i,t in residual.items():
                    if i not in z or i not in q:outside=max(outside,abs(t))
                scores.append(sum(residual.values()))
            direct[a,b]=scores
    # Independent shortest arrival method. No use of either the product or the counter prediction.
    def reach(p,mode):
        d=defaultdict(D)
        for i,t in p.items():
            for j,c in edges(i,mode):d[j]+=c*t
        return dict(d)
    @lru_cache(None)
    def arrival_a(a,s,mode):return reach(reach(point(a,s),mode),mode)
    @lru_cache(None)
    def arrival_b(b,k,mode):return reach(line(b,k),mode)
    def interaction(a,b,s,k,mode,sa,sb):
        x=arrival_a(a,s,mode);y=arrival_b(b,k,mode)
        q=D(0)
        for i in x.keys()&y.keys():
            assert max(abs(z) for z in i[:3])<=7
            u=base(2,i,mode);p=x[i]*sa;r=y[i]*sb
            if mode!='linear':q+=F(u+p+r)-F(u+p)-F(u+r)+F(u)
        return q
    rows=[];worst=D(0);gpu_bg=0
    for mode in ('arith','empty','linear','flat','long'):
        for s in (range(5) if mode=='arith' else [0]):
            for sa,sb in ([(1,1),(-1,1),(1,-1),(-1,-1),(0,1),(1,0)] if mode=='arith' and s==0 else [(1,1)]):
                q={(a,b):[interaction(a,b,s,k,mode,sa,sb) for k in range(5)] for a in AB for b in AB}
                if (mode,s,sa,sb)==('arith',0,1,1):
                    worst=max(abs(x-y) for key in q for x,y in zip(q[key],direct[key]))
                    for a in AB:
                        for i in A[a][2]:
                            if max(map(abs,i[:3]))<=7:gpu_bg=max(gpu_bg,float(abs(base(2,i)-frame(2,i))))
                rows.append(dict(mode=mode,s=s,signs=[sa,sb],absolute=evaluate(q,True),signed=evaluate(q,False)))
    assert max(worst,outside,before)<D('1e-36') and gpu_bg<1e-10
    print(d,'check',worst,outside,before,gpu_bg,flush=True)
    for z in rows:print(z['mode'],z['s'],z['signs'],z['absolute']['correct'],z['absolute']['abstain'],z['signed']['correct'])
    F.cache_clear()
    return dict(axis=d,origin=o,checkpoint_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),gpu_bg=gpu_bg,stencil_error=str(worst),outside_error=str(outside),pre_contact=str(before),responses=[[str(x) for x in direct[a,b]] for a in AB for b in AB],tests=rows)
if __name__=='__main__':
    results=[solve(d) for d in range(3)]
    Path('local.json').write_text(json.dumps(results,indent=1,default=float)+'\n')
