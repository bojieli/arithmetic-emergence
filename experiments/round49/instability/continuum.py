"""Half-cycle monodromy by a change of variables, plus retuned discrete-time orbits."""
from floquet import *
def quarter(K,A,N):
    # b/A = sin(z), z decreases from pi/2 to zero, dz/dx ->0 at zero.
    grid=[]
    for i in range(2*N+1):
        x=1-i/(2*N)
        z=m.pi/2*x**4
        if i==0:
            shape=-1.
        elif x==0:
            grid.append((0.,0.))
            continue
        else:
            shape=(m.tan(z)**2)*2*m.log(m.sin(z))
        coeff=K+a*(1-2*m.log(A)+shape)
        dt=2*m.pi*x**3/m.sqrt(coeff)/N
        grid.append((dt,dt*2*a*(1+m.log(A*m.sin(z)))))
    T=sum(p*(1 if i in (0,2*N) else 4 if i%2 else 2) for i,(p,_) in enumerate(grid))/6
    return grid,T
def mono(grid,T,D):
    X,Y=1+0j,1j
    for i in range(0,len(grid)-1,2):
        h,u=grid[i];k,v=grid[i+1];l,w=grid[i+2]
        v-=k*D
        x1=h*Y;y1=(u-h*D)*X
        x2=k*(Y+.5*y1);y2=v*(X+.5*x1)
        x3=k*(Y+.5*y2);y3=v*(X+.5*x2)
        x4=l*(Y+y3);y4=(w-l*D)*(X+x3)
        X+=(x1+2*x2+2*x3+x4)/6
        Y+=(y1+2*y2+2*y3+y4)/6
    det=X.real*Y.imag-X.imag*Y.real
    trace=2*(X.real*Y.imag+X.imag*Y.real)/det
    return dict(trace=trace,defect=det-1,growth=m.acosh(max(1.,abs(trace)/2))/(2*T))
def tuned(K,P,period):
    def criterion(dt):
        u=trajectory(1.,1/dt,K,P//2+1)
        return u[-1]-u[-3]
    l=.97*period/P;r=1.03*period/P
    assert criterion(l)*criterion(r)<0
    for _ in range(60):
        x=(l+r)/2
        if criterion(l)*criterion(x)>0:l=x
        else:r=x
    dt=(l+r)/2
    u=trajectory(1.,1/dt,K,P*2)
    delta=max(abs(u[i]+u[i+P//2]) for i in range(P))
    assert delta<1e-8
    return dt,delta,u[:P//2]
def main():
    spec=json.loads((root/'spectrum20.json').read_text())
    W=profile(128,4)['lam']
    K=1+2*spec['profile']['lam']+W
    indices=[i for i,w in enumerate(spec['weight']) if w>1e-14]
    fixed=[]
    for N in (512,1024,2048):
        grid,T=quarter(K,1.,N)
        modes=[dict(index=i,D=spec['values'][i],weight=spec['weight'][i],**mono(grid,T,1+spec['values'][i]+W)) for i in indices]
        positive=[q for q in modes if q['growth']>1e-6]
        print(N,4*T,len(indices),max(abs(q['defect']) for q in modes),positive)
        fixed.append(dict(N=N,period=4*T,dominant=positive,n_accessible=len(indices),
                          max_defect=max(abs(q['defect']) for q in modes)))
    variable=[]
    for P in [54,110,218,434,870,1742,3486]:
        dt,delta,u=tuned(K,P,4*T)
        modes=[dict(index=i,D=spec['values'][i],weight=spec['weight'][i],
                    growth=rate(1+spec['values'][i]+W,u,1/dt)) for i in indices]
        active=[r for r in modes if r['growth']>1e-6]
        print(P,dt,delta,active)
        variable.append(dict(P=P,dt=dt,defect=delta,active=active))
    (root/'continuum.json').write_text(json.dumps(dict(fixed=fixed,retuned=variable),indent=2,allow_nan=False)+'\n')
if __name__=='__main__':main()
