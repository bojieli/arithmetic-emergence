from symbol import *
def test():
    M,W=20,24;N=M*W
    def adj(x,w,r,k):
        return [((w*M+(x+k)%M)*5+r), (w*M+x)*5+(r+x*k)%5, (((w+k)%W)*M+x)*5+r]
    geom=[[(d,j) for d in (1,5,4) for k in (d,-d) for j in adj(i%M,i//M,r,k)] for i in range(N) for r in range(5)]
    co=[(cos(tau*r/5),-sin(tau*r/5),cos(2*tau*r/5),-sin(2*tau*r/5)) for r in range(5)]
    a=[[.02*cos(.13*i),.017*cos(.21*i),.021*sin(.24*i),.013*sin(.4*i),.03*cos(.103*i)] for i in range(N)]
    p=[[.025*sin(.11*i),.011*cos(.12*i),.022*sin(.18*i),.015*sin(.5*i),.02*cos(.067*i)] for i in range(N)]
    def expand(a):return [q[0]+sum(v*w for v,w in zip(q[1:],t)) for q in a for t in co]
    def avg(a):return [v for j in range(0,len(a),5) for v in [sum(a[j:j+5])/5]*5]
    def project(a):
        return [[sum(y)/5]+[sum(v*t[k] for v,t in zip(y,co))*.4 for k in range(4)] for j in range(0,len(a),5) for y in [a[j:j+5]]]
    raw=iter(Path('kernel.txt').read_text().splitlines());out=[]
    for index,n in enumerate([2,4,16]):
        k=K/n**2;h=1+K-k
        def lap(a):return [sum((k if d==1 else h)*(v-a[j]) for d,j in geom[i] if d!=4) for i,v in enumerate(a)]
        def filt(a):return [q-z/C for q,z in zip(a,lap(a))]
        resid=expand(a);prev=expand(p);L=lap(resid)
        for full in [0,1]:
            D={1:k,5:h,4:0.} if full else {1:.8*k,4:.2*k,5:0.}
            def force(u):
                ordinary=avg(u);S=filt(ordinary)
                v=[t-z+s for t,z,s in zip(u,ordinary,S)]
                b=[s/sqrt(1+s*s) for s in S]
                y=[];z=[]
                for i,w in enumerate(v):
                    M2=.5*sum(D[d]*(w-v[j])**2 for d,j in geom[i])
                    y.append(gamma*sum(D[d]*(b[i]+b[j])*(w-v[j]) for d,j in geom[i]))
                    z.append(gamma*M2/(1+S[i]**2)**1.5-S[i]**5/n**4)
                scalar=filt(avg([t+q for t,q in zip(y,z)]))
                return [t-q+s for t,q,s in zip(y,avg(y),scalar)]
            for idx,sgn in enumerate([0,1,-1]):
                ordinary=[sgn*.01*e[0]*(cos(tau*(i%M)/M)+sin(tau*(i%M)/M)) for i in range(N) for _ in range(5)]
                u=[v+z for v,z in zip(resid,ordinary)]
                add=[t-z for t,z in zip(force(u),force(ordinary))]
                base=[2*x-y+.04*(f[0]*x-l) for x,y,l in zip(resid,prev,L)]
                next_field=project([q+.04*t for q,t in zip(base,add)])
                errors=[]
                for j,y in enumerate(next_field):
                    i,site,*saved=map(float,next(raw).split())
                    assert i==10*index+full*3+idx and site==j
                    errors.extend(abs(x-t) for x,t in zip(saved,y))
                mx=max(errors)
                delta=mx/(.04*max(map(abs,add)))
                assert mx<1e-14 and delta<1e-6
                out.append(dict(n=n,full=full,sign=sgn,abs=mx,relative_to_interaction=delta))
    assert next(raw,None) is None
    return out
if __name__=='__main__':
    data=test()
    Path('kernel.json').write_text(json.dumps(data,indent=2)+'\n')
    print(max(t['abs'] for t in data),max(t['relative_to_interaction'] for t in data))
