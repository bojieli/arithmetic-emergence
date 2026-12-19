from ellipse import *
def gen(name,rng,j):
    u=t[1:]
    if name=='drop':
        g=rng.random(720)>.1
        for a in np.flatnonzero(~g):
            if not all(g[max(a-2,0):a]):g[a]=True
        u=u[g]
    h=u[:len(u)//4*4].reshape(-1,4).copy()
    if name=='swap':
        for row in h:
            k=rng.integers(3);row[k:k+2]=row[k:k+2][::-1]
    return [np.r_[0,h[:,k]]for k in list(itertools.permutations(range(4)))[j%24]]
@lru_cache(None)
def base(k):
    x=samples('isolated',k)[:721,0]
    return zeta(x)
def pack(ids):
    u=np.sort(np.unique(np.concatenate(ids)))
    z=base('l')[u]
    w=np.unwrap(np.angle(z));m=np.unwrap(np.angle(base('m')[u]))
    arrays=[]
    for i,f in enumerate(ids):
        y=np.array([projected(raw(j,'l' if i<2 else 'm')[0][f,0]) for j in ([0]if i%2==0 else range(1,5))])
        arrays.append((np.searchsorted(u,f),y))
    return w,m,z,arrays
def estimate(p,C,n=12,align=4):
    w,m,z,arrs=p
    goal=C[arrs[0][0]]
    curves=[]
    for i,(index,exposed) in enumerate(arrs):
        v=w if i<2 else m
        y=interp(v,C,exposed.ravel(),n).reshape(exposed.shape)-C[index]
        curves.append(np.array([interp(C[index],q,goal,align)for q in y]))
    return curves[3]-curves[2]-curves[1]+curves[0]
def main():
    f,r=data();targets=contrast(slopes(t,f[:,1])),contrast(slopes(t,r))
    rng=np.random.default_rng(922)
    for name in ['four','swap','drop']:
        out=[]
        for j in range(24):
            ids=gen(name,rng,j)
            p=pack(ids)
            for h,d in [(2,2),(3,0),(3,2),(4,2)]:
                C=ellipse(p[2],h,d)
                for n in [8,12,16]:
                    z=estimate(p,C,n)
                    out.append(dict(h=h,d=d,n=n,**scores(z,[C[p[3][0][0]]],ids[0],targets)))
        for h,d,n in sorted(set((q['h'],q['d'],q['n'])for q in out)):
            sub=[q for q in out if (q['h'],q['d'],q['n'])==(h,d,n)]
            print(name,h,d,n,sum(q['phaseOK']for q in sub),np.nanmedian([[q['phase'],q['phaseR']]for q in sub],axis=0))
if __name__=='__main__':main()
