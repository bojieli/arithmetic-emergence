"""Origin return with first two ticks independently predicted and high-precision nonlinear evolution."""
from decimal import Decimal as D,getcontext
from functools import lru_cache
import math,json,subprocess,tempfile
from pathlib import Path
home=Path(__file__).resolve().parent
getcontext().prec=52
c=D('.04')
@lru_cache(None)
def f(x):return x*(D('1.72')+D('.004')*(x*x).ln()) if x else D(0)
@lru_cache(None)
def graph(m,w):
    def idx(x,y,z,t):return (((x%m*m+y%m)*5+z%5)*w+t%w)
    return [(idx(x+1,y,z,t),idx(x-1,y,z,t),idx(x,y+1,z+x,t),idx(x,y-1,z-x,t),idx(x,y,z,t+1),idx(x,y,z,t-1)) for x in range(m) for y in range(m) for z in range(5) for t in range(w)]
@lru_cache(None)
def solve(m,w,base,T):
    g=graph(m,w)
    u=[D(base)]*len(g);p=u.copy();u[0]+=1
    trace=[]
    for t in range(T+1):
        trace.append([u[0],*[u[(((j%m)*m)*5)*w] for j in range(11)],*[u[k%w] for k in range(11)]])
        if t==T:break
        p,u=u,[f(u[i])-p[i]+c*sum(u[j] for j in nb) for i,nb in enumerate(g)]
    return trace
def check(m,w,base):
    L=min(m,w)
    trace=solve(m,w,base,11)
    ref=solve(15,15,base,11)
    mult=4*(m==L)+2*(w==L)
    more=4*(m==L+1)+2*(w==L+1)
    predicted=mult*c**L
    late=more*c**(L+1)
    for period,n,offset in [(m,4,1),(w,2,12)]:
        if period!=L:continue
        for t in range(L):
            x=ref[t][offset+L-t]
            late+=n*c**(L-t)*(f(x+c**t)-f(x))
    x=ref[L][0]
    late+=f(x+predicted)-f(x)
    delta=[u[0]-v[0] for u,v in zip(trace,ref)]
    assert all(x==0 for x in delta[:L])
    assert abs(delta[L]/predicted-1)<D('1e-32') and abs(delta[L+1]/late-1)<D('1e-32')
    print(m,w,base,mult,float(predicted),float(late))
    return dict(m=m,W=w,base=base,loops=mult,next_loops=more,first=str(delta[L]),second=str(delta[L+1]),first_pred=str(predicted),second_pred=str(late))
def horizon():
    plans=[(10,9),(10,10),(10,13),(15,15),(20,19),(30,29),(40,39),(65,65)]
    with tempfile.TemporaryDirectory() as work:
        exe=str(Path(work)/'sim')
        subprocess.run(['c++','-std=c++17','-O3',str(home/'check.cpp'),'-o',exe],check=True)
        out=subprocess.check_output([exe],input=''.join(f'{m} {w}\n' for m,w in plans),text=True)
        high=[float(line.split()[3]) for line in subprocess.check_output([exe],input='-10 9\n',text=True).splitlines()]
    data={p:[] for p in plans}
    axis={p:[] for p in plans}
    for line in out.splitlines():
        m,w,t,ratio,back,*fields=map(float,line.split())
        axis[m,w].append(fields[:6])
        data[m,w].append([ratio,back,*fields[6:]])
    ref=data[plans[-1]];n=(len(ref[0])-2)//4
    rows=[]
    for m,w in plans:
        r=data[m,w];assert len(r)==30 and all(math.isfinite(x) for row in r for x in row)
        trace=[]
        for t in range(30):
            gap=[a-b for a,b in zip(r[t][2:],ref[t][2:])]
            trace.append([t,r[t][0],*r[t][2:6],*gap[:4],*[max(map(abs,gap[i::4])) for i in range(4)]])
        def hit(k,sd):
            return next((v[0] for v in trace if abs(v[k])>sd),None)
        hits={str(sd):[hit(i,sd) for i in range(6,14)] for sd in [0.,1.e-10,1.e-6,1.e-3]}
        result=dict(m=m,W=w,ball_size=n,hits=hits,trace=trace)
        rows.append(result)
        print(m,w,hits,trace[-1])
    x=2*.04**5*1.5*(math.exp(-16/6)-math.exp(-25/6))
    assert abs(rows[0]['trace'][5][7]-x)<2.e-15
    base=1.5*(math.exp(-16/6)-math.exp(-25/6))
    change=0.
    for q in [0,1,2]:
        t=5-q
        u,v=axis[65,65][t][2*q:2*q+2]
        du=base*.04**t*(1 if q else 2)
        change+=(2 if q else 1)*.04**q*v*.008*math.log1p(du/u)
    assert abs(change-rows[0]['trace'][6][8])<2.e-15
    print('early corrections',x,change,high[28:])
    return dict(rows=rows,high_uniform=high,early_prediction=[x,change])
if __name__=='__main__':
    exact=[check(m,w,base) for base in ['0','.5'] for m,w in [(10,9),(10,10),(10,11),(10,13),(15,9)]]
    rows=horizon()
    (home/'results.json').write_text(json.dumps(dict(exact=exact,**rows),indent=1)+'\n')
