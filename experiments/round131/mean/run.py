import math as m, subprocess as sp, tempfile, pathlib, os, json
os.chdir(pathlib.Path(__file__).resolve().parent)
sp.run(['shasum','-a','256','-c','protocol.sha256'],check=True)
with tempfile.TemporaryDirectory() as d:
    exe=d+'/solve'
    sp.run(['c++','-std=c++17','-O3','solve.cpp','-o',exe],check=True)
    raw=sp.check_output([exe],text=True)
pathlib.Path('raw.txt').write_text(raw)
keys='M L n maxHamiltonianPoissonResidual maxLapsePoissonResidual H Kdot KdotRelativeError N0 N2 Nquarter D Ddot U0 U0minusU2'.split()
rows=[dict(zip(keys,map(float,line.split()),strict=True)) for line in raw.splitlines()]
uniform=rows.pop(0)
assert abs(uniform['H']**2/(8*m.pi*.01/(3*16**3))-1)<1e-10
assert all(max(abs(r[key]) for key in keys[3:5]+['KdotRelativeError'])<1e-10 for r in rows)
def radial(M,res):
    h=1/res
    r=[i*h for i in range(10*res+1)]
    mass=[M*m.exp(-x*x)/m.pi**1.5 for x in r]
    def potential(src):
        inside=[0.]
        outside=[0.]
        for j in range(1,len(r)):
            inside.append(inside[-1]+h/2*(src[j]*r[j]**2+src[j-1]*r[j-1]**2))
            outside.append(outside[-1]+h/2*(src[-j]*r[-j]+src[-j-1]*r[-j-1]))
        return [2*m.pi*((a/x if x else 0)+b) for a,x,b in zip(inside,r,reversed(outside))]
    p=f=[1.]*len(r)
    for _ in range(8):
        p=[1+v for v in potential([a/b for a,b in zip(mass,p)])]
        f=[1-v for v in potential([a*c/b**2 for a,b,c in zip(mass,p,f)])]
    i=2*res
    return dict(N0=f[0]/p[0],N2=f[i]/p[i],D=h*(sum(x*x for x in p[1:i])+.5*(p[0]**2+p[i]**2)),ADM=2*r[-1]*(p[-1]-1))
isolated={}
for M in [.01,1e-5]:
    a,b,c=[radial(M,k) for k in [250,500,1000]]
    fine={j:(4*c[j]-b[j])/3 for j in c}
    fine['refinementError']=max(abs(fine[j]-(4*b[j]-a[j])/3) for j in c)
    isolated[M]=fine
for r in rows:
    M,L=r['M'],r['L']
    s=isolated[M]
    r.update(HL=r['H']*L,effectiveMass=3*r['H']**2*L**3/(8*m.pi),
             dN0=r['N0']-s['N0'],dD=r['D']-s['D'],
             contrastCorrection=(r['N2']-r['N0'])-(s['N2']-s['N0']),
             ratioCorrection=r['N2']/r['N0']-s['N2']/s['N0'],
             linearContrastCorrection=r['U0minusU2']-M*(2/m.sqrt(m.pi)-m.erf(2)/2),
             leadingContrastCorrection=-8*m.pi*M/(3*L**3),
             inferredConstant=(r['U0']/M-2/m.sqrt(m.pi)-m.pi/L**3)*L)
    if r['n']==4*L:print({k:r[k] for k in 'M L HL effectiveMass dN0 dD contrastCorrection ratioCorrection linearContrastCorrection leadingContrastCorrection inferredConstant'.split()})
print(isolated)
pathlib.Path('results.json').write_text(json.dumps(dict(columns=keys,uniform=uniform,isolated=isolated,cubes=rows),indent=2)+'\n')
