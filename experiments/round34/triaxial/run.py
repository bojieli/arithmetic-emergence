"""Three central commutators and orientation averages. Python 3 stdlib."""
import math,cmath,random,itertools,json
from math import sin,cos,tanh,sinh,exp,pi,sqrt
from pathlib import Path

X=pi/2
dot=lambda u,v:sum(a*b for a,b in zip(u,v))
norm=lambda u:sqrt(dot(u,u))
unit=lambda u:tuple(a/norm(u) for a in u)
P=lambda z:z*(5*z*z-3)/2
axes=[(1,0,0),(0,1,0),(0,0,1)]
pole=unit((1,1,1))
directions=axes+[pole,unit((1,1,0)),unit((1,-1,-1))]
for k in range(12):
    z=(2*k+1)/12-1;phi=k*pi*(sqrt(5)-1)
    directions.append((sqrt(1-z*z)*cos(phi),sqrt(1-z*z)*sin(phi),z))

def graph():
    # Ordered edges X,Y,W add w to center y, x to center w, y to center x.
    checks=0
    for p in [2,3,5,8,12,48,192]:
        for j,a,b in itertools.product(range(3),range(-4,5),range(-4,5)):
            v=[-3,7,1];s=[0,0,0]
            for axis,t in [((j+1)%3,a),((j+2)%3,b),((j+1)%3,-a),((j+2)%3,-b)]:
                d=1 if t>=0 else -1
                for _ in range(abs(t)):
                    s[(axis+1)%3]=(s[(axis+1)%3]+d*v[(axis+2)%3])%p
                    v[axis]+=d
            assert v==[-3,7,1] and s==[a*b%p if k==j else 0 for k in range(3)]
            checks+=1
    return checks

def shell(R,biased=True):
    # Midpoint quadrature on a hemisphere plus antipodes.
    cells=[]
    for i in range(R):
        z=(i+.5)/R; r=sqrt(1-z*z)
        for j in range(2*R):
            t=pi*(j+.5)/R
            b=(r*cos(t),r*sin(t),z)
            m=tuple(round(R*v) for v in b)
            d=P(dot(b,pole)) if biased else 0
            cells.append((m,1+d))
            cells.append((tuple(-v for v in m),1-d))
    return cells

def analytic(m,n):
    if not m:return 1+0j
    t=m*X
    j3=(15/t**4-6/t**2)*sin(t)-(15/t**3-1/t)*cos(t)
    return complex(sin(t)/t,-j3*P(dot(n,pole)))

def evaluate(R,cells):
    S=sum(w for _,w in cells)
    heat=[0.]*len(directions);D=0.
    avg=[0.,0.,0.];loop=[[0j]*5 for _ in axes]
    for m,w in cells:
        size=norm(m);xi=X*size/R
        pref=w*xi/sinh(xi);D+=pref
        c=xi/tanh(xi)
        for j in range(3):
            avg[j]+=w*m[j]/R
            for k in range(5):loop[j][k]+=w*cmath.exp(1j*X*m[j]*k/R)
        for j,n in enumerate(directions):
            heat[j]+=pref*exp(-c+(c-1)*(dot(m,n)/size)**2)
    heat=[a/D for a in heat];avg=[a/S for a in avg]
    loop=[[v/S for v in row] for row in loop]
    errors=max(abs(analytic(m,axes[j])-loop[j][m]) for j,m in itertools.product(range(3),range(5)))
    return dict(R=R,samples=len(cells),mean_field_over_X=avg,heat=heat,spread=max(heat)-min(heat),
                loop_error=errors,loop=[[[z.real,z.imag] for z in row] for row in loop])

def decode(data,sigma):
    # Fixed continuum codebook, one known oriented coordinate plane per trial.
    rng=random.Random(341)
    success=total=0
    for a,b,j in itertools.product(range(-2,3),range(-2,3),range(3)):
        prod=a*b
        amp=complex(*data['loop'][j][abs(prod)])
        if prod<0:amp=amp.conjugate()
        for _ in range(100):
            obs=amp+complex(rng.gauss(0,sigma),rng.gauss(0,sigma))
            found=min(range(-4,5),key=lambda m:abs(analytic(m,axes[j])-obs))
            success+=found==prod;total+=1
    return dict(sigma=sigma,hits=success,total=total)

def main():
    equal=evaluate(1,[(tuple(d*v for v in u),1.) for u in axes for d in (-1,1)])
    biased=[evaluate(R,shell(R)) for R in [8,16,32,64]]
    un=evaluate(64,shell(64,False))
    assert all(abs(a-b)<1e-12 for a,b in zip(un['heat'],biased[-1]['heat']))
    assert max(abs(z[1]) for row in un['loop'] for z in row)<1e-12
    assert equal['spread']>.01 and biased[-1]['spread']<.001
    tests=[decode(biased[-1],s) for s in [0,.003,.01,.03]]
    assert tests[0]['hits']==tests[0]['total']
    dmin=min(abs(analytic(i,axes[0])-analytic(j,axes[0])) for i,j in itertools.combinations(range(-4,5),2))
    z=X/tanh(X)
    print(graph(),equal['heat'][:4],equal['spread'],exp(1-z),dmin,tests)
    for case in biased:print(case['R'],case['spread'],case['loop_error'],case['mean_field_over_X'],case['heat'][0],case['loop'][0])
    data=dict(graph=graph(),single_ratio=exp(1-z),axis_mixture=equal,uniform=un,shells=biased,dmin=dmin,tests=tests)
    Path(__file__).with_name('results.json').write_text(json.dumps(data,indent=1)+'\n')
if __name__=='__main__':main()
