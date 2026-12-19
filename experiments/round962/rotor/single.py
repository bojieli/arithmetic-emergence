from pert import *
def trial(k):
    initial=np.eye(N,dtype=int)[k]
    *_,v=test(initial,12000)
    hits=np.where(v==0)[0][(-initial[0])%4::4]
    states={}
    for i in hits:
        count=np.bincount(v[:i],minlength=125)+initial
        j=count[0]//4
        if j<3:continue
        ab=(pop(j-2),pop(j-1))
        z=count-4*j
        if z.min()<-8 or z.max()>0 or np.any(states.setdefault(ab,z)!=z):return 'state'
    edges={}
    for ab in states:
      for g in range(2):
        if ab[0]==ab[1]==g:continue
        bits=ab+(g,)
        r=states[ab].copy()
        out=[];p=0
        while True:
            out.append(p)
            if not -8<=r[p]<4:return 'memory'
            y=bits[2+r[p]//4]^(int(r[p]%4).bit_count()%2)
            r[p]+=1;p=links[p,2*y]
            if p==0 and r[p]==4:break
            if len(out)>=700:return 'time'
        if np.any(r-4!=states[bits[1:]]):return 'transition'
        edges[bits]=np.array(out)
    return edges
if __name__=='__main__':
 from collections import Counter
 a=[trial(k) for k in range(N)]
 print(Counter(t if type(t)==str else 'pass' for t in a))
 print(len(set(tuple(tuple(t[k]) for k in sorted(t)) for t in a if type(t)==dict)))
 print([k for k,t in enumerate(a) if type(t)!=dict])
