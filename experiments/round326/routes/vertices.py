from prepare import *
# Direct spatial sums of Taylor coefficients at one site.
def validate():
    checks=[]
    for r in make():
        if r['drop'] or r['level']>1 or r['gamma']==0:continue
        n=r['n'];K=m.K0/n**2;H=1+m.K0-K
        q=2*m.pi*r['q']/r['N'];b=2*m.pi*r['r']/r['N']
        edges=[(j,3*(K if abs(j)==1 else H)) for j in [-5,-1,1,5]]
        L=lambda u:m.symbols(u,n)[0]
        T=lambda u:m.symbols(u,n)[2]
        def terms(x,y):
            M=sum(w*(x-z)**2/2 for w,z in zip([w for _,w in edges],y))
            B=sum(w*(x+z)*(x-z) for (_,w),z in zip(edges,y))
            C=sum(w*(x**3+z**3)*(x-z) for (_,w),z in zip(edges,y))
            return M+B,-.5*(3*x*x*M+C)
        def v(a):return [T(a)*cmath.exp(1j*a*j) for j,w in edges]
        diff=[]
        for a,c in [(q,q),(q,2*q),(q,b),(2*q,b),(b,b),(q,3*q),(2*q,2*q)]:
            z=terms(T(a)+T(c),[x+y for x,y in zip(v(a),v(c))])[0]-terms(T(a),v(a))[0]-terms(T(c),v(c))[0]
            z*=T(a+c)
            p=T(a)*T(c)*T(a+c)*(L(a)+L(c)+L(a+c))
            diff.append(abs(z/p-1))
        x=terms(T(q),v(q))[1]*T(4*q)
        y=-.5*T(4*q)*T(q)**4*(4*L(q)-1.5*L(2*q)-L(3*q)+L(4*q))
        checks.append([n,r['group'],max(diff),abs(x/y-1)])
    print(max(x[2] for x in checks),max(x[3] for x in checks))
    assert max(max(x[2:]) for x in checks)<1e-8
    Path('vertices.json').write_text(json.dumps(checks,indent=2)+'\n')
if __name__=='__main__':validate()
