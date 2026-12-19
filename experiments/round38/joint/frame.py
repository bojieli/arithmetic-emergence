"""No generator labels enter reconstruct(). Standard library Python 3."""
from collections import Counter,deque
from pathlib import Path
import random,json,itertools
D=(1,-1,2,-2)
def build(m,p,seed,kind='linear'):
    rng=random.Random(seed)
    pts=list(itertools.product(range(m),range(m),range(p)))
    keys=list(range(len(pts)));rng.shuffle(keys)
    ids=dict(zip(pts,keys))
    adj=[None]*len(pts);hidden=[None]*len(pts)
    for x,y,z in pts:
        val={'linear':x,'flat':0,'parity':x%2,'defect':x+int(x==9)}[kind]
        links={k:ids[(x+(k if abs(k)==1 else 0))%m,(y+(k//2 if abs(k)==2 else 0))%m,(z+(k//2*val if abs(k)==2 else 0))%p] for k in D}
        u=ids[x,y,z];hidden[u]=links
        adj[u]=list(links.values());rng.shuffle(adj[u])
    return adj,hidden

class Failure(Exception):pass
def need(cond,why):
    if not cond:raise Failure(why)
def local(G,u):
    # A simple eight-cycle consists of two length-four paths meeting
    # only at the root and the far vertex.
    front=[(u,)]
    for depth in range(3):
        front=[path+(v,) for path in front for v in G[path[-1]] if v not in path]
    mid={};pairs=Counter();triples=Counter()
    for _,a,b,c in front:
        for x in G[c]:
            if x in (u,a,b,c):continue
            L=mid.setdefault(x,[])
            for d,e,f in L:
                if a in (d,e,f) or b in (d,e,f) or c in (d,e,f):continue
                pairs[a,d]+=1;pairs[d,a]+=1
                triples[d,a,b]+=1;triples[a,d,e]+=1
            L.append((a,b,c))
    return pairs,triples

def reconstruct(G):
    need(all(len(row)==4 and len(set(row))==4 and all(i in G[k] for k in row) for i,row in enumerate(G)),'degree')
    op=[];turn=[];stats=Counter()
    for u,row in enumerate(G):
        P,T=local(G,u)
        O={}
        for i in row:
            z=sorted((P[i,j],j) for j in row if j!=i)
            need(z[0][0]<z[1][0]==z[2][0],'no unique opposite')
            O[i]=z[0][1]
            stats['two',z[0][0],z[1][0]]+=1
        need(all(O[O[i]]==i for i in row),'opposite mismatch')
        op.append(O);turn.append(T)
    start=0
    x=G[start][0];y=next(j for j in G[start] if j not in (x,op[start][x]))
    labels=[None]*len(G);labels[start]={1:x,-1:op[start][x],2:y,-2:op[start][y]}
    todo=deque([start])
    while todo:
        u=todo.popleft()
        for k,v in labels[u].items():
            axis=3-abs(k)
            a=labels[u][axis]
            # a -> u -> v -> b. More 8-cycles means the final step
            # reverses the a -> u step, hence b is on the +axis side.
            z=sorted((turn[u][a,v,b],b) for b in G[v] if b not in (u,op[v][u]))
            need(z[0][0]<z[1][0],'transport tie')
            stats['three',z[0][0],z[1][0]]+=1
            b=z[1][1]
            fresh={-k:u,k:op[v][u],axis:b,-axis:op[v][b]}
            if labels[v] is None:
                labels[v]=fresh;todo.append(v)
            else:need(labels[v]==fresh,'path dependent')
    need(all(labels),'disconnected')
    return labels,{str(k):v for k,v in stats.items()}

def walk(L,u,word):
    for k in word:u=L[u][k]
    return u
def discover(L):
    # Seek the first nonidentity reduced word commuting as a permutation
    # with all directions. Require the learned exchange law globally.
    skipped=[]
    for length in range(1,5):
        for word in itertools.product(D,repeat=length):
            if any(x==-y for x,y in zip(word,word[1:])):continue
            if walk(L,0,word)==0:continue
            if any(walk(L,L[0][g],word)!=L[walk(L,0,word)][g] for g in D):continue
            C=[walk(L,u,word) for u in range(len(L))]
            if all(C[L[u][g]]==L[C[u]][g] for u in range(len(L)) for g in D):
                if all(C[L[L[u][2]][1]]==L[L[u][1]][2] for u in range(len(L))):
                    return C,word,skipped
                skipped.append(word)
    raise Failure('no short central word')
def inspect(L):
    C=[walk(L,u,[1,2,-1,-2]) for u in range(len(L))]
    need(all(C[L[u][g]]==L[C[u]][g] for u in range(len(L)) for g in D),'noncentral')
    unseen=set(range(len(L)));periods=set()
    while unseen:
        start=next(iter(unseen));v=start;size=0
        while v in unseen:
            unseen.remove(v);size+=1;v=C[v]
        need(v==start,'not permutation')
        periods.add(size)
    need(len(periods)==1 and min(periods)>1,'period')
    return C,periods.pop()

def test(L,C,p):
    rng=random.Random(9280)
    def check(word):
        # One integer position counter and a running sum, no rectangle product.
        x=y=z=0
        for g in word:
            if abs(g)==1:x+=g
            else:y+=g//2;z+=x if g==2 else -x
        u=rng.randrange(len(L))
        end=walk(L,u,word)
        v=walk(L,u,[2 if y>0 else -2]*abs(y)+[1 if x>0 else -1]*abs(x))
        for _ in range(z%p):v=C[v]
        assert end==v
        return u,end,z
    sides=[i for i in range(-21,22) if abs(i)>=5]
    for a,b in itertools.product(sides,repeat=2):
        t=[1 if a>0 else -1]*abs(a)+[2 if b>0 else -2]*abs(b)
        u,v,z=check(t+[-k for k in t])
        assert z==a*b
    for _ in range(1000):check(rng.choices(D,k=137))
    return len(sides)**2+1000

def compare_balls():
    # Same graph order and isomorphic radius-four balls even as marked graphs.
    graphs=[build(m,p,12) for m,p in [(40,5),(20,20)]]
    def ball(G,L):
        vs={0};order=[0]
        for _ in range(4):
            for u in order[:]:
                for k in D:
                    v=L[u][k]
                    if v not in vs:order.append(v);vs.add(v)
        rank={v:i for i,v in enumerate(order)}
        return [[rank.get(L[v][k],-1) for k in D] for v in order]
    u,v=[ball(G,L) for G,L in graphs]
    assert u==v
    return len(u)
def main():
    rows=[]
    for m,p,kind in [(9,9,'linear'),(10,5,'linear'),(14,7,'linear'),(12,12,'linear'),(17,17,'linear'),
                     (10,1,'flat'),(12,12,'parity'),(12,12,'defect'),(12,2,'linear'),(12,3,'linear'),(12,4,'linear'),(8,8,'linear')]:
        G,H=build(m,p,72+p,kind)
        row=dict(m=m,p=p,kind=kind,V=len(G))
        try:
            L,stats=reconstruct(G)
            C0,word,skipped=discover(L)
            row["other_central_before_exchange"]=skipped
            C,k=inspect(L)
            need(C==C0,'no unit exchange')
            row['word']=word
            # Ground truth is consulted only by the scorer.
            f={d:next(t for t in D if H[0][t]==L[0][d]) for d in D}
            assert all(H[u][f[d]]==L[u][d] for u in range(len(G)) for d in D)
            assert k==p and kind=='linear'
            count=0
            for a in D:
                for b in D:
                    if abs(a)==abs(b):continue
                    perm={1:a,-1:-a,2:b,-2:-b}
                    # Verify each rooted automorphism by unlabeled BFS extension.
                    T={0:0};todo=deque([0])
                    while todo:
                        u=todo.popleft()
                        for d in D:
                            v=L[u][d];t=L[T[u]][perm[d]]
                            if v in T:assert T[v]==t
                            else:T[v]=t;todo.append(v)
                    assert len(set(T.values()))==len(G)
                    count+=1
            row['root_automorphisms']=count
            row.update(stats=stats,period=k,frame=f,heldout=test(L,C,k))
            # Same uncolored graph, different valid permutation labeling.
            flip=[{d:(v if abs(d)==1 else L[u][-d]) for d,v in L[u].items()} for u in range(len(G))]
            assert all(walk(flip,u,(1,2,-1,-2))==walk(L,u,(2,1,-2,-1)) for u in range(len(G)))
            # Reverse only one complete Y cycle to hide a noncentral protocol.
            u=0
            while True:
                flip[u][2],flip[u][-2]=flip[u][-2],flip[u][2]
                u=L[u][2]
                if not u:break
            assert all(set(G[u])==set(flip[u].values()) and flip[flip[u][d]][-d]==u for u in range(len(G)) for d in D)
            try:inspect(flip);assert False
            except Failure as e:row['alternative']=str(e)
        except Failure as e:
            row['abstain']=str(e)
            assert not (m>=9 and p>=5 and kind=='linear')
        rows.append(row);print(row)
    size=compare_balls();print('ball',size)
    Path(__file__).with_name('results.json').write_text(json.dumps(dict(ball_size=size,rows=rows),indent=2)+'\n')
if __name__=='__main__':main()
