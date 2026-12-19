from same import *
states={}
for j in range(2,len(i)-1):
    count=np.bincount(w[:i[j]],minlength=125)-4*j
    ab=tuple(p[j-2:j])
    assert np.array_equal(count,states.setdefault(ab,count))
assert len(states)==4
edges={}
def transit(ab,c):
    j=0
    bits=ab+(c,)
    r=states[ab].copy()
    out=[]
    while True:
        out.append(j)
        assert -8<=r[j]<4
        v=bits[2+r[j]//4] ^ (int(r[j]%4).bit_count()%2)
        r[j]+=1
        j=links[j,2*v]
        if j==0 and r[j]==4:break
        assert len(out)<530
    assert np.array_equal(r-4,states[bits[1:]])
    return np.array(out)
for ab in sorted(states):
    for g in [0,1]:
        if ab[0]==ab[1]==g:continue
        y=transit(ab,g)
        edges[ab+(g,)]=y
        print(ab,g,len(y),states[ab].min(),states[ab].max())
# no Thue-Morse triples with all symbols equal. 01 recurs after 2,3,4 digits.
def explore(s):
    if len(s)>2 and s[-2:]==(0,1):
        yield s
        return
    assert len(s)<7
    for g in [0,1]:
        if s[-1]==s[-2]==g:continue
        yield from explore(s+(g,))
paths,shared,_=variants([0,1])
for s in explore((0,1)):
    path=np.concatenate([edges[s[j:j+3]] for j in range(len(s)-2)])
    assert any(np.array_equal(path,q) for q in paths)
    assert np.all(np.bincount(path)==len(path)//125)
    assert np.array_equal(path[-shared:],paths[0][-shared:])
    print(s,len(path),len(path)//125)
print('shared suffix',shared)
print('startup first cut at',i[4])
assert np.array_equal(p[2:4],[0,1])
