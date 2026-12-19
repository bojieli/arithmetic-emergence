from math import *
import cmath,subprocess,tempfile,json
from pathlib import Path
root=Path(__file__).resolve().parent
K=.20890894205034952
A=84.79318771573914
B=35.209983648649875
f=[-.8+.2*log(u) for u in (A,B,B,A)]
r=1+.04*f[0];e=[2/(1+r),2*r/(1+r)];e+=e[::-1]
Z=4/sum(1/(e[i]*e[i-1]) for i in range(4))
def design(r,eps):
    k=K*eps**2;l=1+K-k
    def L(a):
        return [sum(w*((4-2*cos(tau*r*i*t/25))*a[i]-a[(i+t)%25]-a[(i-t)%25]) for t,w in ((1,k),(5,l))) for i in range(25)]
    x=[1.]*25
    for j in range(500):
        y=[(8*k if r==5 else 12)*t-u for t,u in zip(x,L(x))]
        if r==5:y=y[:5]*5
        x=[t/max(y) for t in y]
    lam=sum(t*u for t,u in zip(x,L(x)))/sum(t*t for t in x)
    assert max(abs(t-lam*u) for t,u in zip(L(x),x))<1e-10
    a,b,c,d=1,0,0,1
    p,q,s,t=0,0,0,0
    for u,h in zip(f,e):
        v=2+.04*(u-lam)
        p,q,s,t=v*p-s+.08*lam*h*a,v*q-t+.08*lam*h*b,p,q
        a,b,c,d=v*a-c,v*b-d,a,b
    phase=acos((a+d)/2)
    prev=(cmath.exp(-1j*phase)-a)/b
    v,u=1,prev
    weight=0
    for h,j in zip(e,f):
        weight+=h*abs(v)**2/4
        v,u=(2+.04*(j-lam))*v-u,v
    acc=.001*weight*lam*sum(t*t for t in x)/(50*Z)
    sens=.001*(p+t)/(2*phase*sin(phase))
    return [prev.real,prev.imag,*x],dict(lam=lam,theta=phase,sens=sens,acc=acc)
cases=[(2**k,1.,r,0) for r in (5,1) for k in range(3,10)]
cases+=[(8,-1.,5,0),(8,.5,5,0),(256,.5,1,0)]
def generate():
    rows=[]
    for i,(n,h,r,full) in enumerate(cases):
        pars=design(r,1/n)[0] if r else [0]*11
        rows.append([i,32*n if r else 8,1/n,h,r,full,*pars])
    data=''.join(' '.join(map(str,row))+'\n' for row in rows)
    with tempfile.TemporaryDirectory() as d:
        exe=d+'/sim'
        subprocess.run(['c++','-O3','-std=c++17',str(root/'sim.cpp'),'-o',exe],check=True)
        with (root/'raw.txt').open('w') as f:
            subprocess.run([exe],input=data,stdout=f,text=True,check=True)
if __name__=='__main__':generate()
def predict(r,h):
    # Standing x profile and rotating z phase. All amplitudes in slow normalization.
    x=[1,0,0,0,0] if r==1 else design(5,.125)[0][2:7]
    norm=sum(t*t for t in x)
    M=[K*.5*((t-x[i-1])**2+(t-x[(i+1)%5])**2+4*(1-(cos(tau*i/5) if r==5 else 0))*t*t) for i,t in enumerate(x)]
    # M counts spatial energy for the complex mode. Its real counter average is M/2.
    E2=sum(v**2 for v in e)/4;E3=sum(v**3 for v in e)/4
    lam=sum(M)/norm
    omega=sqrt(lam*E2/Z)
    modes=[]
    for k in range(5):
        q=tau*k/5
        freq=sqrt(4*K*sin(q/2)**2*E2/Z)
        modes.append((freq,[sum(M[j]*cos(q*(i-j)) for j in range(5))/5 for i in range(5)]))
    def neutral(t):
        return [.001*E3*(h/e[0])**2/(2*Z)*sum((t*t/2 if k==0 else (1-cos(q*t))/q**2)*y[i] for k,(q,y) in enumerate(modes)) for i in range(5)]
    interval=6.4
    def integrand(t):
        return sin(omega*(interval-t))**2*sum(v*z for v,z in zip(M,neutral(t)))
    N=2048
    area=sum((1 if j in (0,N) else 2 if j%2==0 else 4)*integrand(j*interval/N) for j in range(N+1))*interval/(3*N)
    phi=.002*E3*area/(norm*omega*Z)
    return dict(lam=lam,omega=omega,x=x,sites=neutral(interval),mean=sum(neutral(interval))/5,phase=phi)
def score():
    data=[list(map(float,t.split())) for t in (root/'raw.txt').read_text().splitlines()]
    out=[]
    for i,(n,h,r,full) in enumerate(cases):
        a,b,c=data[i*3:i*3+3]
        assert all(t[3]<1 and t[2]==32*n for t in (a,b,c))
        z=lambda y:complex(*y[9:11])
        row=dict(n=n,amp=h,r=r,peak=max(y[3] for y in (a,b,c)),mean=b[4],rms=b[5],opposite=c[4],
                 impulse=b[7],predicted_impulse=b[6]*.001,force_error=b[8],sites=b[15:20],
                 phase=cmath.phase(z(b)/z(a)),phase_minus=cmath.phase(z(c)/z(a)),forecast=predict(r,h))
        v=design(r,1/n)[1]
        row.update(lam=v['lam']*n*n,omega=v['theta']*n/.8)
        print(i,row['lam'],row['mean'],row['forecast']['mean'],row['phase'],row['forecast']['phase'])
        out.append(row)
    (root/'results.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':score()
