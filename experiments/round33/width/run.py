from pathlib import Path
import subprocess,tempfile,math,json,cmath
from math import pi,sqrt,sin,exp
cfg=[(n,r,0,1.) for n in (2,4,8) for r in (0,1,-2,3,5)]+[(4,r,s,A) for r in (1,3) for s in (0,1) for A in (.5,1.5)]
cfg=[(*z,6) for z in cfg]+[(4,r,0,1.,radius) for r in (0,1,5) for radius in (7,8)]
def predict(n,r,s,A,radius):
    p=12*n*n
    x=y=z=0
    for dx,dy in ((1,0),(0,1),(-1,0),(0,-1)):
        for _ in range(n):
            z=(z+dy*x)%p;x+=dx;y+=dy
    B=cmath.phase(cmath.exp(2j*pi*r*z/p))
    beta=(.1+sqrt(.01+B*B))/2
    W=1.1+2*beta+s*B*B-.1*math.log(A*A)
    return B,sqrt(W),sqrt(.5/beta),(W+.05)*A*A*pi/beta*sqrt(pi/.1)
with tempfile.TemporaryDirectory() as d:
    exe=Path(d)/'field'
    subprocess.run(['c++','-std=c++17','-O3','field.cpp','-o',exe],check=True)
    out=subprocess.check_output([exe],input=''.join(' '.join(map(str,k))+'\n' for k in cfg),text=True)
rows=[]
for k,line in zip(cfg,out.splitlines()):
    _,_,_,_,steps,residual,w,x,E,I=map(float,line.split())
    B,*pred=predict(*k)
    error=[abs(a/b-1) for a,b in zip((w,x,E),pred)]
    assert residual<2.01e-8
    rows.append(dict(cfg=k,phase=B,pred=pred,numerical=[w,x,E],errors=error,steps=steps,residual=residual,identity=abs(E/(I*(w*w+.05))-1)))
    print(k,steps,residual,error,flush=True)
for r in (0,1,5):
    tests=[row for row in rows if row['cfg'][:4]==(4,r,0,1.)]
    print(r,max(abs(x/y-1) for x,y in zip(tests[0]['numerical'],tests[-1]['numerical'])))
print(max(t['identity'] for t in rows))
Path('results.json').write_text(json.dumps(rows,indent=2)+'\n')
