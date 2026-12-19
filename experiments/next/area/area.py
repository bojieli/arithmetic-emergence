"""Path experiment: independence from timing, dependence on geometry."""
import math,itertools,random,csv,json,pathlib,collections
root=pathlib.Path(__file__).resolve().parent
def evolve(word):
    # read only local gate commands
    x,y=0,0
    for cmd in word:
        if cmd=='X':x+=y
        elif cmd=='x':x-=y
        elif cmd=='Y':y+=1
        elif cmd=='y':y-=1
    return x,y
def shoelace(word):
    path=[(0,0)]
    for cmd in word:
        du,dv={'X':(1,0),'x':(-1,0),'Y':(0,1),'y':(0,-1)}[cmd]
        u,v=path[-1];path.append((u+du,v+dv))
    assert path[-1]==(0,0)
    return sum(v*p-u*q for (u,v),(p,q) in zip(path,path[1:]))//2
hist=collections.Counter()
for w in itertools.product('XxYy',repeat=8):
    if w.count('X')!=w.count('x') or w.count('Y')!=w.count('y'):continue
    x,y=evolve(w)
    assert y==0 and x==shoelace(w)
    hist[x]+=1
assert sum(hist.values())==4900
def cycle(a,b,phi,harmonic,warp,steps=1024):
    # State p,q: unforced oscillator pairs. Clock c,s is internal.
    # Bilinear transducer: integrate second oscillator times first velocity.
    def field(z):
        c,s,p,q,r,v,h=z
        speed=1+warp*c
        return (-s,c,-speed*q,speed*p,-harmonic*speed*v,harmonic*speed*r,v*speed*q/math.pi)
    def plus(z,d,f):return tuple(x+f*y for x,y in zip(z,d))
    z=(1.,0.,a,0.,b*math.cos(phi),b*math.sin(phi),0.)
    dt=math.tau/steps
    for _ in range(steps):
        j=field(z);k=field(plus(z,j,dt/2));l=field(plus(z,k,dt/2));m=field(plus(z,l,dt))
        z=tuple(a+dt*(b+2*c+2*d+e)/6 for a,b,c,d,e in zip(z,j,k,l,m))
    return z[-1]
rows=[]
for a,b in itertools.product(range(-4,5),repeat=2):
    for name,phi,n,w in [('ideal',0,1,0),('warp',0,1,.85),('phase',math.pi/3,1,.85),('quadrature',math.pi/2,1,.85),('double',0,2,.85)]:
        x=cycle(a,b,phi,n,w,256); y=cycle(a,b,phi,n,w,512)
        target=a*b*(math.cos(phi) if n==1 else 0)
        rows.append([a,b,name,x,y,target,abs(y-target)])
assert max(r[-1] for r in rows)<1e-5
with (root/'area.csv').open('w',newline='') as f:
    w=csv.writer(f);w.writerow(['a','b','trial','coarse','fine','prediction','error']);w.writerows(rows)
out=dict(histogram=dict(sorted(hist.items())),max_error=max(r[-1] for r in rows),max_grid_diff=max(abs(r[3]-r[4]) for r in rows))
print(out);(root/'loops.json').write_text(json.dumps(out,indent=2)+'\n')
