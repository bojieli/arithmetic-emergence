"""Independent all-vertex counter and special-root checks. No rotor, group or path imports."""
from itertools import product
from collections import Counter
from pathlib import Path
import numpy as np
from hashlib import sha256
base=Path('../../round962/rotor')
def mul(a,b):
    x,y,z=a//25,a//5%5,a%5
    X,Y,Z=b//25,b//5%5,b%5
    return 25*((x+X)%5)+5*((y+Y)%5)+(z+Z+x*Y)%5
def step(p,b):
    return mul([25,5][b],p)
def bit(m):
    assert m>=0
    return 1-(m.bit_count()&1)
B=np.random.default_rng(718).permutation(np.repeat([81,169,324,484,841],25)).tolist()
def stack(w,g):
    return tuple(B[mul(h,g)] for h in w)
def read(tag):
    data=(base/(tag+'.txt')).read_bytes()
    print(tag,'sha256',sha256(data).hexdigest())
    rows={}
    for j,line in enumerate(data.splitlines()):
        n,g,*q=map(int,line.split())
        assert n==len(q) and g==j%125
        rows.setdefault(g,[]).append(tuple(q))
    assert len(rows)==125
    return rows
def allwalk(origin=0):
    root=origin
    count=[0]*125;w=[];seen={};states={}
    for k in range(7500):
        if root==origin and count[root]%4==0:
            m=count[root]//4
            ab=tuple(bit(j) for j in range(m-2,m)) if m>=2 else ()
            state=tuple(x-4*m for x in count)
            seen[m]=len(w)
            if ab:
                if ab in states and state!=states[ab]:
                    print('revised',m,ab,min(state),max(state));raise AssertionError
                states[ab]=state
        w.append(root)
        b=bit(count[root]);count[root]+=1
        root=step(root,b)
    return w,states,seen
def transition(states,a,b,c):
    u=list(states[(a,b)])
    p=0;w=[]
    while True:
        w.append(p)
        assert len(w)<=600 and -8<=u[p]<4
        t,k=divmod(u[p],4)
        v=[a,b,c][t+2]^(k.bit_count()&1)
        u[p]+=1
        p=step(p,v)
        if p==0 and u[0]==4:break
    assert tuple(x-4 for x in u)==states[b,c]
    return w
def uniform(w):
    return len(w)%125==0 and all(w.count(g)==len(w)//125 for g in range(125))
def verifyall():
    w,states,seen=allwalk()
    print('startup',list(seen.items())[:7])
    assert len(states)==4
    tr={}
    for a,b,c in product(range(2),repeat=3):
        if a==b==c:continue
        tr[(a,b,c)]=transition(states,a,b,c)
        print('edge',a,b,c,'size',len(tr[a,b,c]),'deficits',sorted(Counter(states[a,b]).items()))
    returns={}
    todo=[(0,1)]
    while todo:
        t=todo.pop()
        if len(t)>2 and t[-2:]==(0,1):
            word=sum((tr[t[k:k+3]] for k in range(len(t)-2)),[])
            assert uniform(word)
            returns[t]=word
            print('return',t,'size',len(word))
            continue
        assert len(t)<=6
        for b in [0,1]:
            if t[-2:]==(b,b):continue
            todo.append(t+(b,))
    cuts=list(map(int,(base/'cuts.txt').read_text().split()))
    assert len(cuts)==125
    words=list(returns.values())
    common=next(i for i,t in enumerate(zip(*(reversed(u) for u in words))) if len(set(t))>1)
    print('common suffix',common,'cuts',min(cuts),max(cuts))
    assert 0<=min(cuts) and max(cuts)<=common
    data=read('allwords')
    for g,k in enumerate(cuts):
        expected=[stack(a[-k:]+a[:-k],g) for a in words]
        assert Counter(expected)==Counter(data[g])
        for a,b in product(words,repeat=2):
            if k:assert b[-k:]+a[:-k]==a[-k:]+a[:-k]
    assert (bit(2),bit(3))==(0,1)
    for p in range(125):
        for h in [25,5]:
            assert mul(h,p)==step(p,int(h==5))
        assert sorted(mul(p,g) for g in range(125))==list(range(125))
        for h in range(125):
            assert all(mul(mul(u,h),p)==mul(u,mul(h,p)) for u in [25,5])
    idx=seen[4]
    for k in cuts:
        assert idx>=k
        if k:assert w[idx-k:idx]==words[0][-k:]
    print('all-vertex outputs match, first cut',idx,'earliest shifted',idx-max(cuts))
def special(a,bit0):
    r=a.copy();z=0;p=0;w=[]
    while True:
        w.append(p)
        if p:
            r[p]=1-r[p]
            p=step(p,r[p])
        else:
            p=step(p,bit0^z)
            z+=1
        assert len(w)<=250
        if p==0 and z==2:return r,w
def verifyroot():
    a=[0]*125;prefix=0
    for i in range(3):
        r,A=special(a,1);s,B=special(a,0)
        assert r==s
        print('root pair',i,len(A),len(B),r==a)
        if r==a:break
        assert len(A)==len(B)
        prefix+=len(A)
        a=r
    assert r==s==a and uniform(A) and uniform(B) and A!=B
    rows=read('words')
    for g in range(125):
        assert [stack(A+B,g),stack(B+A,g)]==rows[g]
    print('distinguished root outputs match, first pair starts after',prefix)
if __name__=='__main__':
    verifyall();verifyroot()
