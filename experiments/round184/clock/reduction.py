from score_helpers import *
def compress(records,n):
    nodes=[math.cos((i+.5)*pi/(n+1)) for i in range(n+1)]
    T=[[math.cos((i+.5)*pi*j/(n+1))*(1 if j==0 else 2)/(n+1) for j in range(n+1)]for i in range(n+1)]
    def prep(xs):
        x0=max(map(abs,xs))
        return x0,[[math.cos(j*math.acos(x/x0))for x in xs]for j in range(n+1)]
    p=[v[0]for v in records[0]]
    X,F=prep(p);Y,G=prep([x-D/2 for x in p[1:]])
    def weight(Tj,A,field):
        moments=[sum(u*y for u,y in zip(t,A))for t in Tj]
        if field:moments[1::2]=[0j]*len(moments[1::2])
        else:moments=[1j*m.imag if j%2 else m.real for j,m in enumerate(moments)]
        return [sum(m*y for m,y in zip(moments,t))for t in T]
    rows=[]
    for record in records:
        p,u,J=zip(*record)
        rows.append((weight(F,u,True),weight(G,J[1:],False)))
    return nodes,X,Y,rows
def forecast_moment(z,ks,s,mu):
    nodes,X,Y,rows=z
    def avg(u,x):return sum(cm*cmath.exp(w*x)for cm,w in zip(u,nodes))
    out={}
    for k in ks:
        ell=30*c2*k*(1/math.sqrt(mass**2+c2*k**2)-1/math.sqrt(mu**2+c2*k**2))
        a=[];x=[]
        for f,j in rows:
            pos=cmath.phase(avg(j,Y*k/s**2))/D-ell
            x.append(pos)
            i=math.floor(pos/dt);v=pos/dt-i
            q=X*(.5*k/s**2+1j*(ell+dt*i))
            a.append(cmath.phase((1-v)*avg(f,q)+v*avg(f,q+1j*dt*X)))
        out[k]=unwrap(a),x
    return out
def check(name,s,mu):
    truth=json.load(open(name+'.json'));ref=truth['rest']
    rows=[[]for i in range(321)]
    for z in Path(name+'0.dat').read_text().splitlines():
        t,p,x,y,w,h=map(float,z.split());rows[int(t)].append((p,complex(x,y),complex(w,h)))
    cases={float(k):raw(name,float(k)) for k in truth['data']}
    scores=[]
    for n in (12,16,20,24):
        model=forecast_moment(compress(rows[:301],n),list(cases),s,mu)
        results=[]
        for k,(x,p,_) in cases.items():
            a,v=model[k]
            ta,tb=age(a[-1],ref),age(p[-1],ref)
            results.append(dict(k=k,position=diff(v,x),phase=diff(a,p),delay=abs(ta-tb)/abs(30-tb) if ta!=None else None))
        print(name,n,*[max(t[key]if t[key]!=None else 999 for t in results)for key in ('position','phase','delay')])
        scores.append(dict(shape=name,n=n,errors=results))
    return scores
json.dump(check('focal',.2,.9)+check('broad',.4,.75),open('moments.json','w'),indent=1)
