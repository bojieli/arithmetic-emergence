"""Neutral-pair common paths, relative strips, and center momentum probes."""
import cmath,math,subprocess,tempfile,json,random
from pathlib import Path
from itertools import product
root=Path(__file__).resolve().parent
rng=random.Random(3312)

def check_reduction():
    err=0.
    for _ in range(512):
        a,b=([rng.randint(-4,4) for i in range(3)] for j in range(2))
        k=[rng.uniform(-2,2) for i in range(3)]
        beta=rng.uniform(-3,3)
        eps=rng.uniform(-1,1)
        def phase(u,v):
            return cmath.exp(.5j*(sum(z*(x+y) for z,x,y in zip(k,u,v))-beta*(u[0]+v[0])*(u[1]-v[1])))
        for i in range(3):
            u,v=a[:],b[:]
            u[i]+=1
            v[i]-=1
            al=beta if i==1 else 0.
            lhs=((1+eps)*phase(u,b)*cmath.exp(1j*al*a[0])+
                 (1-eps)*phase(a,v)*cmath.exp(1j*al*b[0]))/phase(a,b)
            q=k[i]+[-beta*(a[1]-b[1]),beta*(a[0]-b[0]),0][i]
            rhs=2*complex(math.cos(q/2),eps*math.sin(q/2))
            err=max(err,abs(lhs-rhs))
    assert err<1e-12
    return err

def strips(p):
    hits=common=total=0
    for a,b in product(range(p),repeat=2):
        # Each entry denotes two simultaneous displacements in the base.
        pair=[(1,0,1,0)]*a+[(0,1,0,1)]*b+[(-1,0,-1,0)]*a+[(0,-1,0,-1)]*b
        strip=([(1,0,0,0)]+[(0,1,0,1)]*b+[(-1,0,0,0)]+[(0,-1,0,-1)]*b)*a
        def read(path):
            x,y,X,Y=3,1,3,1
            area=dist=budget=0
            for dx,dy,dX,dY in path:
                area+=x*dy-X*dY
                x+=dx; y+=dy; X+=dX; Y+=dY
                dist=max(dist,abs(x-X),abs(y-Y))
                budget+=abs(dy)+abs(dX)
            assert (x,y,X,Y)==(3,1,3,1) and abs(area)<=dist*budget
            return area,dist
        A,D=read(strip)
        M,E=read(pair)
        assert D<=1 and E==0 and A==a*b and M==0
        for label in range(p):
            target=a*b*label%p
            hits+=label*A%p==target
            common+=label*M%p==target
            total+=1
    return dict(p=p,total=total,strip_hits=hits,common_hits=common)

def solve():
    asks=[]
    def add(U,r,e,n=0,L=None,q=None):
        if L is None:L={16:10,32:8,64:6,128:6,256:6}[U]
        if q is None:q=.5 if n else math.pi/2
        asks.append((L,U,r,e,q,n))
    for U in (16,32,64,128,256):
        for e in (0.,.5):
            for r in (0,1,3,6):add(U,r,e)
        add(U,1,.5,12)
    for r in range(12):
        add(16,r,.5,8)
        add(16,r,.5)
    for e in (0.,-.5,1.):
        add(16,1,e,8)
    for n in (4,16,24):
        add(16,1,.5,n)
    add(16,1,.5,8,13)
    add(16,1,.5,8,q=.25)
    add(16,1,.5,8,q=1.)
    add(16,1,0.,0,13)
    asks=list(dict.fromkeys(asks))
    with tempfile.TemporaryDirectory() as tmp:
        exe=Path(tmp)/'pair'
        subprocess.run(['c++','-std=c++17','-O3',str(root/'pair.cpp'),'-o',exe],check=True)
        out=subprocess.check_output([exe],input=''.join(' '.join(map(str,(*row,row[4])))+'\n' for row in asks),text=True)
        rectangles=[]
        for scale in (.01,.1,.2):
            pairs=list(product(range(1,6),repeat=2))
            commands=''.join(f"8 16 1 .5 {a*scale/2} 6 {b*scale/2}\n" for a,b in pairs)
            lines=subprocess.check_output([exe],input=commands,text=True).splitlines()
            phase=[float(line.split()[0]) for line in lines]
            inferred=[z/phase[0] for z in phase]
            errors=[abs(x-a*b) for x,(a,b) in zip(inferred,pairs)]
            noise={}
            for sigma in (1.e-8,1.e-6,5.e-6):
                count=sum(round((z+rng.gauss(0.,sigma))/phase[0])==a*b
                          for z,(a,b) in zip(phase,pairs) for _ in range(200))
                noise[str(sigma)]=count
            rectangles.append(dict(noise_hits_5000=noise,scale=scale,unit=phase[0],worst=max(errors),
                correct=sum(z<.5 for z in errors),pairs=pairs,phase=phase,
                min_projected_success=min(float(line.split()[3]) for line in lines)))
    bands=[];loops=[]
    for args,line in zip(asks,out.splitlines()):
        a=dict(zip(('L','U','r','eps','q','n'),args))
        if a['n']:
            keys=('angle','min_overlap','max_external_residual','projected_success')
            dest=loops
        else:
            keys=('shift','contact','offset_contact','contact_energy_cost','vx','vy','vw','max_external_residual')
            dest=bands
        a.update(zip(keys,map(float,line.split())))
        if a['n']==0:
            a['anisotropy']=abs(a['vx']/a['vw']-1)
            assert abs(a['vx']-a['vy'])<1e-10
        dest.append(a)
    assert len(bands)+len(loops)==len(asks)
    assert abs(bands[1]['vx']-.278393)<1e-6
    select=lambda x:x['U']==16 and x['eps']==.5 and x['L']==10
    roots={x['r']:x['shift'] for x in bands if select(x)}
    wilson={x['r']:x['angle'] for x in loops if select(x) and x['n']==8 and x['q']==.5}
    assert len(roots)==len(wilson)==12
    for r in range(12):
        assert abs(roots[r]-roots[-r%12])<1e-11
        assert abs(wilson[r]+wilson[-r%12])<1e-11
    gap=min(abs(roots[j]-roots[i]) for i in range(7) for j in range(i))
    phasegap=min(abs(wilson[i]) for i in range(1,6))
    assert gap>1.e-5 and phasegap>1.e-6
    print(rectangles[0]["unit"])
    return dict(rectangles=rectangles,bands=bands,loops=loops,min_unsigned_shift_spacing=gap,min_nonself_phase=phasegap)
res=dict(link_check=check_reduction(),routes=[strips(p) for p in (5,12,23)],**solve())
(root/'results.json').write_text(json.dumps(res,indent=2)+'\n')
print(res['link_check'],res['routes'],res['min_unsigned_shift_spacing'],res['min_nonself_phase'])
for x in res['bands']:
    if x['r']==1: print(x)
for x in res['loops']:print(*[x[k] for k in ('L','U','eps','r','q','n','angle')])
