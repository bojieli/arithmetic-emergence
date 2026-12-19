"""Marked rectangles, mixed rectangles and anonymous vertex echoes. Python 3.10+."""
from pathlib import Path
from collections import Counter
import json, math, itertools

O=(0,0,0,0)
def move(s,g,c,p):
    x,y,w,z=s
    d=1 if g.isupper() else -1
    if g in 'Xx':
        x+=d
        if c is None:z=-z
    elif g in 'Yy':
        y+=d
        z+=(-d*(x%2) if c is None else d*x)
    else:
        assert g in 'Ww'
        w+=d
        if c is not None:z+=c*d*x
    return x,y,w,z%p if p else z

def walk(s,u,c,p):
    for letter in u:s=move(s,letter,c,p)
    return s
def inv(a):return a[::-1].swapcase()
def power(a,n):return (a if n>=0 else inv(a))*abs(n)
def comm(a,b):return a+b+inv(a)+inv(b)
def raw(c,p,L):
    # Count all walks through length L whose base displacement can still vanish.
    d={O:1}; ans=[1]
    for t in range(1,L+1):
        e=Counter()
        for u,m in d.items():
            for g in 'XxYyWw':
                x,y,w,z=move(u,g,c,p)
                if abs(x)+abs(y)+abs(w)<=L-t:e[x,y,w,z]+=m
        d=e;ans.append(d.get(O,0))
    return ans
def echo(c,p,L):
    # Independent polynomial propagation on graph via real coefficient recurrence.
    d={O:1};ans=[1]
    for t in range(1,L+1):
        e=Counter()
        for u,m in d.items():
            if sum(map(abs,u[:3]))<=L-t:e[u]+=m*(8 if t%2 else 6)
            for g in 'XxYyWw':
                x,y,w,z=move(u,g,c,p)
                if abs(x)+abs(y)+abs(w)<=L-t:e[x,y,w,z]-=m
        d=e;ans.append(d.get(O,0))
    return ans
def independently(moments):
    a=[1];ans=[1]
    for j in range(1,len(moments)):
        r=8 if j%2 else 6
        a=[x*r-y for x,y in zip(a+[0],[0]+a)]
        ans.append(sum(x*y for x,y in zip(moments,a)))
    return ans
def diff(a,b):return next(([j,x-y] for j,(x,y) in enumerate(zip(a,b)) if x!=y),None)

def main():
    p=12;N=16
    out={'period':p,'models':{},'global':{}}
    base=raw(0,p,N)
    for name,c in [('standard',0),('plus',1),('minus',-1),('five',5),('flip',None)]:
        D=out['models'][name]={}
        a=raw(c,p,N);u=raw(c,0,N)
        d=echo(c,p,N)
        assert d==independently(a)
        D.update(moments=a,unwrapped=u,coefficients_before_phase=d,
            first_vs_standard=diff(a,base),first_vs_unwrapped=diff(a,u))
        print(name,D['first_vs_standard'],D['first_vs_unwrapped'],a[:9])
        Z=comm('X','Y')
        ops={'unit':Z,'double_X':comm('XX','Y'),'double_Y':comm('X','YY'),
             'XW':comm('X','W'),'X_then_Y_minus_W':comm('X','Yw'),
             'X_then_Y_plus_W':comm('X','YW'),'centrality':comm('X',Z),
             'joint':comm('XXX','Yww')+comm('xx','YYYYW')}
        D['tests']={n:walk(O,v,c,p)[-1] for n,v in ops.items()}
        D['plane_orders']=[p//math.gcd(p,D['tests'][n]) for n in ['unit','XW']]
        print(D['tests'])
        hits=trial=0
        for i,j,k in itertools.product(range(-6,7),repeat=3):
            word=comm(power('X',i),power('Y',j)+power('W',k))
            for s in [O,(-3,1,0,5),(2,0,-2,11)]:
                end=walk(s,word,c,p)
                expected=(i%2)*j if c is None else i*(j+c*k)
                assert end==(*s[:3],(s[3]+expected)%p)
                hits+=((expected-i*j)%p==0);trial+=1
        D.update(mixed_trials=trial,matches_standard=hits)
        assert walk(O,Z*p,c,p)==O
    assert out['models']['plus']['moments']==out['models']['minus']['moments']
    for p in [3,4,5,6,8,9,12,15,16,25,31,32]:
        count=0
        for c in [None]+list(range(p)):
            # Recover one family parameter from endpoints compared only to powers of XY.
            orbit=[walk(O,comm('X','Y')*i,c,p) for i in range(p)]
            assert len(set(orbit))==p
            chosen=None if walk(O,comm('X',comm('X','Y')),c,p)!=O else orbit.index(walk(O,comm('X','W'),c,p))
            assert chosen==c
            for a,b,k,d,e,f in itertools.product(range(-1,2),repeat=6):
                word=comm(power('X',a),power('Y',b)+power('W',k))+comm(power('X',d),power('Y',e)+power('W',f))
                val=(a%2)*b+(d%2)*e if chosen is None else a*(b+chosen*k)+d*(e+chosen*f)
                assert walk(O,word,c,p)==orbit[val%p]
                count+=1
        out['global'][p]=count
    print('joint',sum(out['global'].values()))
    # Compare alternative lift of the very same modular graph.
    assert raw(12,12,N)==base
    out['alternative_lift']=diff(base,raw(12,0,N))
    out['flip_late']=diff(raw(None,12,26),raw(None,0,26))
    assert out['flip_late'][0]==26 and out['alternative_lift'][0]==4
    out['gaps']={}
    for p in [3,4,5,8,12,16,32,64,128,256,512,1024,2048]:
        t=math.pi/p
        if math.cos(t)>=math.sin(t)**2:lam=4*math.sin(t/2)**2
        else:lam=4-2*math.sqrt(1+math.sin(t)**2)/math.sin(t)
        omega=math.sqrt(lam*(lam+2))
        r=dict(lambda_min=lam,omega=omega,p_omega=p*omega,loop_frequency=(2*p+2)*omega)
        if p<=128:
            # Direct diagonalization of the two-heading block on a shifted y mesh.
            m=4096
            ans=10.
            for k in range(1,p):
                angle=math.tau*k/p
                for j in range(m):
                    y=(j+.17)*math.tau/m-angle/2
                    a=4-2*math.cos(y);b=4-2*math.cos(y+angle)
                    ans=min(ans,(a+b-math.hypot(a-b,4))/2)
            assert abs(ans-lam)<1e-6
            r['mesh']=ans
        out['gaps'][p]=r
    print(out['alternative_lift'],out['flip_late'],out['gaps'][12],out['gaps'][2048])
    Path(__file__).with_name('results.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':main()
