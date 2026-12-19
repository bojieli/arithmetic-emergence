from pathlib import Path
import math,subprocess,tempfile,json
from math import sin,cos,pi,log
root=Path(__file__).resolve().parent
K=.20890894205034952
C=12*(1+K)
A,B=84.79318771573914,35.209983648649875
U=[A,B,-B,-A]
fp=lambda t:-.8+.2*log(abs(U[t%4]))
e=[1,1+.04*fp(0)];e+=e[::-1]
def lam(q):return 4*K*sin(q/2)**2+4*sin(2.5*q)**2
def design(r,q):
    # R104 charged lower cell and negative phase frequency convention
    a=[1]*5
    for _ in range(400):
        b=[a[(j+1)%5]+a[(j-1)%5]+(4+2*cos(2*pi*r*j/5))*a[j] for j in range(5)]
        a=[v/b[0] for v in b]
    def mode(q):
        l=K*(8-b[0])+lam(q)
        p,t,v,w=1,0,0,1
        for k in range(4):
            g=2+.04*(fp(k)-l)
            p,t,v,w=g*p-v,g*t-w,p,t
        theta=math.acos((p+w)/2)
        return theta,(cos(theta)-p)/t,-sin(theta)/t
    theta,re,im=mode(q)
    v=.2*(mode(q+1e-5)[0]-mode(q-1e-5)[0])/1.6e-5
    return [v,re,im]+a
cases=[]
def add(r=1,q=0,n=30,T=16,width=.8,amp=.075,phase=0,shift=0):
    cases.append(dict(r=r,q=q,n=n,T=T,width=width,amp=amp,phase=phase,shift=shift))
for r in (1,2):
    for q in (0,.12):add(r,q)
    add(r,phase=pi)
    add(r,phase=.73)
    add(r,amp=.0075)
    add(r,amp=.75)
    add(r,shift=1)
    add(r,n=40)
    add(r,n=50,width=1.2,T=24)
add(amp=0)
def generate():
    data=''.join(' '.join(map(str,[i,c['n'],c['T'],c['r'],c['q'],c['amp'],c['width'],c['phase'],c['shift']]+design(c['r'],c['q'])))+'\n' for i,c in enumerate(cases))
    with tempfile.TemporaryDirectory() as d:
        exe=d+'/model'
        subprocess.run(['c++','-std=c++17','-O3',str(root/'model.cpp'),'-o',exe],check=True)
        with (root/'raw.txt').open('w') as out:
            subprocess.run([exe],input=data,text=True,stdout=out,check=True)
if __name__=='__main__':generate()
def analyze():
    lines=(root/'raw.txt').read_text().splitlines()
    verify=list(map(float,lines[0].split()[1:]))
    raw={}
    for line in lines[1:]:
        row=list(map(float,line.split()))
        raw.setdefault((int(row[0]),row[1]),[]).append(row)
    scored=[]
    for i,c in enumerate(cases):
        a,b,d=[raw[i,g] for g in (-1,0,.001)]
        T=c['T']
        assert all(len(v)==T+1 for v in (a,b,d))
        if c['amp']==0:
            assert max(abs(x) for v in (a,b,d) for y in v for x in y[3:])==0
            scored.append(dict(**c,blank=0));continue
        l=lam(2*pi/c['n'])
        H=lambda x:complex(x[10],x[11])
        def W(v):
            return (e[-1]*v[-1][3]-e[0]*v[-1][4]-e[-1]*v[0][3]+e[0]*v[0][4])/.04
        def weighted(v,j):return sum(e[k%4]*v[k][j] for k in range(T))
        J=.001*weighted(a,7)
        W0=W(b);W1=W(d)
        assert abs(W1-weighted(d,6)-weighted(d,5))<1e-6*J
        pred=prev=pred1=prev1=0
        norm=err=norm1=err1=0
        for k in range(T):
            pred,prev=(2+.04*fp(k))*pred-prev+.04*.001*a[k][7],pred
            pred1,prev1=(2+.04*(fp(k)-l))*pred1-prev1+.04*.001*(1-l/C)*complex(*a[k][12:14]),pred1
            norm+=pred**2;norm1+=abs(pred1)**2
            err+=(d[k+1][3]-b[k+1][3]-pred)**2
            err1+=abs(H(d[k+1])-H(b[k+1])-pred1)**2
        E=sum(.5*(y[7]+y[8]-fp(k)*y[9]) for k,y in enumerate(a[:-1]))/T
        scored.append(dict(**c,source=J/T,measured=(W1-W0)/T,control=W0/T,control_fraction=W0/J,
           relative_error=(W1-W0)/J-1,direct_gradient_error=weighted(d,6)/J-1,
           uniform_rms=(err/norm)**.5,harmonic_rms=(err1/norm1)**.5,
           predicted_terminal=pred,measured_terminal=d[-1][3]-b[-1][3],energy=E,
           spatial=sum(y[7] for y in a[:-1])/(2*T),kinetic=sum(y[8] for y in a[:-1])/(2*T),
           onsite=sum(-fp(k)*y[9] for k,y in enumerate(a[:-1]))/(2*T),
           predicted_per_energy=J/T/E,measured_per_energy=(W1-W0)/T/E))
    out=dict(gradient=verify,gradient_relerr=[x/verify[0]-1 for x in verify[1:]],results=scored)
    (root/'results.json').write_text(json.dumps(out,indent=2)+'\n')
    for i,s in enumerate(scored[:-1]):
        print(i,*('%.6g'%s[k] for k in ('source','measured','control_fraction','relative_error','uniform_rms','harmonic_rms','measured_per_energy')))
if __name__=='__main__':analyze()
