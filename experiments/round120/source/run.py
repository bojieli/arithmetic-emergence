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
        return [sum(w*((4-2*cos(tau*r*i*t/9))*a[i]-a[(i+t)%9]-a[(i-t)%9]) for t,w in ((1,k),(5,l))) for i in range(9)]
    x=[1.]*9
    for j in range(2500):
        y=[12*t-u for t,u in zip(x,L(x))]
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
    acc=.001*weight*lam*sum(t*t for t in x)/(18*Z)
    sens=.001*(p+t)/(2*phase*sin(phase))
    return [prev.real,prev.imag,*x],dict(lam=lam,theta=phase,sens=sens,acc=acc)
cases=[]
for r in (4,1):
    for n in (8,16,32,64,128,256,512,1024):
        cases.append((n,1.,r,0))
cases+=[(8,-1.,4,0),(8,.5,4,0),(256,.5,4,0)]
cases+=[(8,.1,0,0),(8,-.1,0,0),(8,.1,0,1),(8,.05,0,0),(32,.1,0,0),(32,.1/32,0,0)]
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
def score():
    data=[list(map(float,t.split())) for t in (root/'raw.txt').read_text().splitlines()]
    out=[]
    for i,(n,h,r,full) in enumerate(cases):
        a,b,c=data[i*3:i*3+3]
        assert all(t[3]<1 and t[2]==(32*n if r else 8) for t in (a,b,c))
        z=lambda y:complex(*y[9:11])
        row=dict(n=n,amp=h,r=r,full=full,peak=max(y[3] for y in (a,b,c)),mean=b[4],rms=b[5],opposite=c[4],
                 impulse=b[7],predicted_impulse=b[6]*.001,force_error=b[8],
                 delta=abs(z(b)-z(a)),charged_even=abs(.5*(z(b)+z(c))-z(a)),
                 phase=cmath.phase(z(b)/z(a)),phase_minus=cmath.phase(z(c)/z(a)))
        if r:
            t=design(r,1/n)[1]
            pred=.5*t['acc']*h*h*6.4**2
            angle=t['sens']*pred/3*8*n*t['theta']
            row.update(**t,mean_forecast=pred,phase_forecast=angle,
              fractional=row['phase']/(8*n*t['theta']),omega=t['theta']*n/.8)
            print(i,'x %.8g pred %.8g phi %.8g pred %.8g frac %.8g'%(b[4],pred,row['phase'],angle,row['fractional']))
        else:
            z1,z9=complex(*b[11:13]),complex(*b[13:15])
            q=2*(9*cmath.phase(z1)-cmath.phase(z9))*9/tau
            row.update(bin1=abs(z1),bin9=abs(z9),phase_index=q%9,
                       decoded=round(q)*4%9)
            print(i,row['delta'],row['charged_even'],abs(z1),abs(z9))
        out.append(row)
    (root/'results.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':score()
