import math,cmath,subprocess,tempfile,json
from pathlib import Path
om=math.sqrt(1.3)
def routes(N,d):
    K=[1,4,2,5,3,6,7,7,7,7]
    D=[(N/6*math.sin(math.pi*k/N))**2 for k in K]
    # fields u and formal conjugate at each positive Fourier label in rotating frame
    Y=[0j]*40
    for j in range(3):
        Y[4*j]=1
        Y[4*j+2]=1j*(math.sqrt(1.3+D[j])-om)
    def derivative(y):
        w=y[::4];h=y[1::4];v=y[2::4];p=y[3::4]
        def sources(x,z):
            def mix(i,j):return x[i]*x[j]+x[i]*z[j]+z[i]*x[j]-z[i]*z[j]
            cubic=-x[0]*x[1]*x[2]+2*z[0]*z[1]*z[2]-sum(x[i]*z[(i+1)%3]*z[(i+2)%3] for i in range(3))
            return [0,0,0,mix(0,1),mix(0,2),mix(1,2),cubic,mix(3,2),mix(4,1),mix(5,0)]
        a=sources(w,h);b=sources(h,w)
        r=[]
        for i,k in enumerate(D):
            s=w[i]+h[i]
            r.extend([v[i],p[i],-2j*om*v[i]-k*w[i]+.1*(s+a[i]),2j*om*p[i]-k*h[i]+.1*(s+b[i])])
        return r
    def plus(y,z,t):return [a+t*b for a,b in zip(y,z)]
    rows=[]
    for t in range(1,8*d+1):
        a=derivative(Y);b=derivative(plus(Y,a,.5/d));c=derivative(plus(Y,b,.5/d));f=derivative(plus(Y,c,1/d))
        Y=[q+(u+2*v+2*w+z)/(6*d) for q,u,v,w,z in zip(Y,a,b,c,f)]
        if not t%d:rows.append(Y[24::4])
    return rows
N=96
r=routes(N,128);fine=routes(N,256)
assert max(abs(x-y) for X,Y in zip(r,fine) for x,y in zip(X,Y))<1e-7
cases=[(N,d,e,b) for d,e in [(64,.04),(128,.02),(256,.01),(512,.005)] for b in (0,5,3,6)]
with tempfile.TemporaryDirectory() as d:
    exe=Path(d)/'run'
    subprocess.run(['c++','-std=c++17','-O3','solve.cpp','-o',exe],check=True)
    raw=subprocess.check_output([exe],input=''.join('%d %d %g %d\n'%row for row in cases),text=True)
checks=[]
for cfg,line in zip(cases,raw.splitlines()):
    q=list(map(float,line.split()));observed=[complex(x,y) for x,y in zip(q[::2],q[1::2])]
    j=[0,5,3,6].index(cfg[-1])
    err=[abs(z-(sum(X)-(X[j] if j else 0))) for z,X in zip(observed,fine)]
    checks.append(dict(cfg=cfg,max_error=max(err),measured=observed))
    print(cfg,max(err))
for i,X in enumerate(fine):
    print(i+1,*[round(abs(z),7) for z in X],abs(sum(X)-X[1])/abs(sum(X)))
Path('results.json').write_text(json.dumps(dict(paths=fine,checks=checks),default=lambda z:[z.real,z.imag],indent=1)+'\n')
