"""Independent enumeration of rectangular paths for every transverse row."""
import functools
from routes import table
T=table()
@functools.lru_cache(None)
def rectangles(n,t,R,Y,Z):
    S=T[((n+2)*10+t)*25:((n+2)*10+t+1)*25]
    out=[]
    for s in (1,-1):
        commands={d:S[5*((Y+s*d)%5)+Z] for d in range(int(s<0),R+1)}
        active=[d for d,h in commands.items() if h in (1,2)]
        paired=set()
        for d in active:
            if d in paired:continue
            h=commands[d]
            if commands.get(d+1)==3-h:
                out.append((s,d,d+1,R+1,h))
                paired.update([d,d+1])
        rest=sorted(set(active)-paired,reverse=True)
        for rank,d in enumerate(rest,1):
            out.append((s,d,R+rank,R+rank+int(bool(paired)),commands[d]))
    return out
