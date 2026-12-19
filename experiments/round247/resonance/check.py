"""Independent real ring evolution using directed edges and explicit DFT."""
import model as m, math, cmath, json
from pathlib import Path
def run(r,sgn):
    N=r['N'];k=r['k'];n=r['n'];m.dim=r['d'];K=m.K0/n**2
    C=12*(1+m.K0);h=.2/n
    links=[(j,m.dim*w) for v,w in [(1,K),(5,1+m.K0-K)] for j in (v,-v)]
    assert r['blend']==0
    def lap(x):
        out=[0.]*N
        for j,w in links:
            for i in range(N):out[i]+=w*(x[i]-x[(i+j)%N])
        return out
    def Q(x,p):
        total=[]
        for i in range(N//2+1):
            q=2*m.pi*i/N
            u=[cmath.exp(-1j*q*j)/N for j in range(N)]
            X=sum(b*c for b,c in zip(x,u))
            P=sum(b*c for b,c in zip(p,u))
            a,b,c,d=m.transfer(q,n,1)
            if i==0:uniform=-b*abs(X-P)**2/(8*h*h);total.append(uniform);continue
            theta=math.acos((a+d)/2)
            total.append((1 if 2*i==N else 2)*theta/(8*h*h*math.sin(theta))*(c*abs(X)**2-b*abs(P)**2+(d-a)*(X.conjugate()*P).real))
        return math.fsum(total),uniform
    a=complex(*r['a']);b=complex(*r['b']);t=sgn*2*r['eps']
    u=[cmath.exp(2j*m.pi*(k*j%N)/N) for j in range(N)]
    v=[cmath.exp(1j*r['phi'])/z**2 for z in u]
    x=[t*(z+w).real for z,w in zip(u,v)]
    p=[t*(a*z+b*w).real for z,w in zip(u,v)]
    results=[]
    for j in range(1025):
        if j in (0,4,1024):
            results.append([r['i'],sgn,j//4,*Q(x,p)])
        if j==1024:break
        L=lap(x);s=[v-l/C for v,l in zip(x,L)]
        f=[1/math.sqrt(1+a*a) for a in s]
        F=[-a**5/n**4 for a in s]
        for delta,w in links:
            for i in range(N):
                k=(i+delta)%N
                e=s[i]-s[k]
                v=r['gamma']*w*e
                F[i]+=v*(.5*e*f[i]**3+s[i]*f[i])
                F[k]-=v*s[i]*f[i]
        b=m.f(1)[j%4]
        x,p=[2*v-u+.04*(b*v-l+g-d/C) for v,u,l,g,d in zip(x,p,L,F,lap(F))],x
    return results
if __name__=='__main__':
    allrows=[z for r in json.loads(Path('schedule.json').read_text()) if r['N']==320 for s in (1,-1) for z in run(r,s)]
    Path('cpu.json').write_text(json.dumps(allrows,indent=2)+'\n')
    if Path('raw.txt').is_file():
        data=[list(map(float,l.split())) for l in Path('raw.txt').read_text().splitlines()]
        err=max(max(abs(x-y) for x,y in zip(a[3:],b[3:]))/a[3] for a in allrows for b in [next(e for e in data if e[:3]==a[:3])])
        print('CPU and GPU maximum absolute error relative to total',err)
        assert err<1e-10
