import math,cmath,subprocess,tempfile,json
from pathlib import Path
om=math.sqrt(1.2)
def disp(r,k):return (math.pi*r/6)**2+k*k
def nu(D):return math.sqrt(D+2.3-math.sqrt(2.3**2+4*1.2*D))
def f(r,k):return nu(disp(r,k))
def root(g):
    a,b=0.,12.
    assert g(a)<0<g(b)
    for _ in range(70):
        c=(a+b)/2
        if g(c)>0:b=c
        else:a=c
    return (a+b)/2
q=root(lambda k:f(1,k)+f(4,-k)-f(5,0))
p=root(lambda k:f(5,0)+f(2,k)-f(7,k))
print(q,p,flush=True)
def routes(u,v,d):
    K=[1,4,2,5,3,6,7,7,7,7]
    D=[disp(i,j) for i,j in zip(K,[u,-u,v,0,u+v,v-u,v,v,v,v])]
    Y=[0j]*40
    for j in range(3):
        freq=nu(D[j])
        ratio=.1/(D[j]-freq**2+2*om*freq-.1)
        Y[j*4:j*4+4]=[1,ratio,1j*freq,1j*ratio*freq]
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
    for t in range(1,640*d+1):
        a=derivative(Y);b=derivative(plus(Y,a,.5/d));c=derivative(plus(Y,b,.5/d));f=derivative(plus(Y,c,1/d))
        Y=[q+(u+2*v+2*w+z)/(6*d) for q,u,v,w,z in zip(Y,a,b,c,f)]
        if t in [z*d for z in (10,20,40,80,160,320,640)]:rows.append(Y[24::4])
    return rows
rows=[]
for u,v,d in [(q,p,32),(q,p,64),(q*1.01,p,32),(q,p*1.01,32),(q*1.03,p,32)]:
    detune=[f(1,u)+f(4,-u)-f(5,0),f(5,0)+f(2,v)-f(7,v),f(1,u)+f(2,v)-f(3,u+v),f(4,-u)+f(2,v)-f(6,v-u)]
    samples=[]
    for t,X in zip((10,20,40,80,160,320,640),routes(u,v,d)):
        z=sum(X);survive=abs(z-X[1])/abs(z)
        samples.append(dict(t=t,paths=X,amp=abs(z),survive=survive))
    print(d,detune,[(round(r['amp'],3),round(r['survive'],4)) for r in samples],flush=True)
    rows.append(dict(u=u,v=v,d=d,detune=detune,samples=samples))
Path('results.json').write_text(json.dumps(rows,default=lambda z:[z.real,z.imag],indent=1)+'\n')
