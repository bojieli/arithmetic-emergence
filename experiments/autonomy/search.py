"""All autonomous pair maps with two exact time readouts, via finite-domain propagation.
Plain Python 3.10+. No third-party solver or algebraic restrictions on the map.
"""
import json,itertools,pathlib
D=pathlib.Path(__file__).resolve().parent

def verify(q,f,t,s):
    for x in range(q*q):
        a,b=divmod(x,q)
        z=x
        for j in range(1,max(t,s)+1):
            z=f[z]
            if j==t and z//q!=(a+b)%q:return False
            if j==s and z//q!=(a*b)%q:return False
    return True

def bits(d):
    while d:
        i=d&-d
        yield i.bit_length()-1
        d-=i

def solve(q,t,s,limit=None):
    n=q*q; N=max(t,s)
    full=(1<<n)-1
    A=[(i//q+i%q)%q for i in range(n)]
    M=[(i//q*(i%q))%q for i in range(n)]
    R=[i//q for i in range(n)]
    obs=[(0,R),(t,A),(s,M)]
    table=[[full]*n for i in range(N+1)]
    table[0]=[1<<x for x in range(n)]
    for k,u in obs:
        for j,v in obs:
            if k>=j:
                for x in range(n):
                    table[k-j][x]&=sum(1<<y for y in range(n) if u[x]==v[y])
    triples=[(i,j,i+j) for i in range(1,N) for j in range(1,N+1-i)]
    # If F^k(x)=F^k(y), their readings at all times >=k must coincide.
    peers=[[[y for y in range(n) if any(k>=j and u[x]!=u[y] for k,u in obs)] for x in range(n)] for j in range(N+1)]
    def propagate(tab):
        dirty=True
        while dirty:
            dirty=False
            for j in range(1,N+1):
                for x,dm in enumerate(tab[j]):
                    if not dm:return False
                    if dm & (dm-1):continue
                    for y in peers[j][x]:
                        if tab[j][y]&dm:
                            tab[j][y]^=dm;dirty=True
                            if not tab[j][y]:return False
            for i,j,k in triples:
                C,P,T=tab[i],tab[j],tab[k]
                for x,dm in enumerate(C):
                    ok=union=0
                    for y in bits(dm):
                        if P[y]&T[x]:
                            ok|=1<<y;union|=P[y]
                    if not ok:return False
                    if ok!=dm:C[x]=ok;dirty=True
                    new=T[x]&union
                    if new!=T[x]:T[x]=new;dirty=True
                    if ok&(ok-1)==0:
                        y=ok.bit_length()-1
                        if P[y]&new!=P[y]:P[y]&=new;dirty=True
                        if not P[y]:return False
        return True
    count=nodes=0;sample=None
    def rec(tab):
        nonlocal count,nodes,sample
        nodes+=1
        if not propagate(tab):return
        if all(x.bit_count()==1 for x in tab[1]):
            f=[x.bit_length()-1 for x in tab[1]]
            if not verify(q,f,t,s):raise AssertionError(f)
            count+=1
            if sample is None:sample=f
            return
        _,j,x=min((m.bit_count(),j,x) for j in range(1,N+1) for x,m in enumerate(tab[j]) if m.bit_count()>1)
        for y in bits(tab[j][x]):
            new=[r.copy() for r in tab];new[j][x]=1<<y
            rec(new)
            if limit and count>=limit:return
    rec(table)
    return dict(q=q,t=t,s=s,count=count,nodes=nodes,witness=sample,exhaustive=(limit is None or count<limit))


def prefix(q,t,s):
    # Independent DFS tracing all paths. Every assignment either extends
    # every unfinished path consistently or is rejected on an observed mismatch.
    F=[None]*(q*q)
    def rec():
        allowed={}
        for i in range(q*q):
            a,b=divmod(i,q)
            z=i
            for j in range(1,max(t,s)+1):
                need=[]
                if j==t:need.append((a+b)%q)
                if j==s:need.append(a*b%q)
                if F[z] is None:
                    if need:
                        if z in allowed:need.append(allowed[z])
                        if len(set(need))>1:return 0
                        allowed[z]=need[0]
                    break
                z=F[z]
                if any(z//q!=k for k in need):return 0
        if allowed:
            idx=next(iter(allowed));start=allowed[idx]*q;end=start+q
        elif None in F:
            idx=F.index(None);start=0;end=q*q
        else:return 1
        total=0
        for y in range(start,end):
            F[idx]=y
            total+=rec()
        F[idx]=None
        return total
    return rec()

if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    results=[]
    for q in [2,3,4]:
        for t,s in itertools.product(range(1,7),repeat=2):
            row=solve(q,t,s)
            if q==2:assert row['count']==sum(verify(q,f,t,s) for f in itertools.product(range(4),repeat=4))
            if q==3 and min(t,s)<=2:assert prefix(q,t,s)==row["count"]
            if t==1 and s==2:assert row['count']==1
            if t%s==0:assert row['count']==0
            results.append(row)
            print(q,t,s,row['count'],row['nodes'],flush=True)
    for t in [2,3]:
        row=solve(6,t,6,1)
        assert row['count']==1
        row['witness_violates_mod3']=any(x//6%3==y//6%3 and x%3==y%3 and
            (u//6%3,u%3)!=(v//6%3,v%3) for x,u in enumerate(row['witness'])
            for y,v in enumerate(row['witness']))
        assert row['witness_violates_mod3']
        results.append(row)
    (D/'search.json').write_text(json.dumps(results,indent=2)+'\n')
