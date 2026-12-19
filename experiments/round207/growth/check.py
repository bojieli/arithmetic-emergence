from collections import deque
from math import exp, fsum
import json
def load(name):return json.load(open(name+'.json'))
def check(key,data,wdata):
    L=10;N=10000
    def index(x,y,w,z):return ((x*10+y)*10+w)*5+z
    adj=[];long=[]
    for i in range(N):
        x=i//500;y=i//50%10;w=i//5%10;z=i%5
        for step,dest in ((1,adj),(5,long)):
            row=[]
            for sign in (-1,1):
                a=sign*step;turn,t=divmod(w+a,10)
                row.extend([index((x+a)%20,y,w,z),index(x,(y+a)%10,w,(z+x*a)%5),
                            index((x+10*turn*key['wrap'])%20,y,t,z)])
            dest.append(row)
    D=[-1]*N;D[0]=0
    q=deque([0])
    while q:
        u=q.popleft()
        for v in adj[u]:
            if D[v]==-1:D[v]=D[u]+1;q.append(v)
    assert min(D)==0 and max(D)==key['diameter']
    assert [sum(v<=r for v in D) for r in (6,12,24,48,96)]==data['B']
    assert sum(v<=2 for v in D)==29
    p=[1]+[0]*(N-1)
    for j in range(10):p=[sum(p[v] for v in row) for row in adj]
    assert p[0]==638920-2*key['wrap']
    out={'wrap':key['wrap'],'diameter':max(D),'rooted_10':p[0]}
    K=.20890894205034952
    for label,k,w,ref in [('unit',1,0,data['P'][0]),('weighted',K/64,1+K-K/64,wdata[0])]:
        p=[1.]+[0.]*(N-1);a=exp(-6*(k+w));result=[a]
        # Positive Taylor expansion of exp(tA) through order 48 at t=1.
        for j in range(1,49):
            p=[(k*sum(p[v] for v in u)+w*sum(p[v] for v in l))/j for u,l in zip(adj,long)]
            result.append(a*p[0])
        err=abs(fsum(result)-ref)
        assert err<1e-13
        out[label+'_error']=err
    return out
r=[check(k,s,w) for k,s,w in zip(load('key'),load('signals'),load('weighted')) if (k['L'],k['d'],k['m'])==(10,3,5)]
assert len(r)==2
print(json.dumps(r,indent=2))
