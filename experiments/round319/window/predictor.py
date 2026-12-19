from scale import *
def times(P):
    return sorted({0,*[1<<j for j in range(P.bit_length())],*[P*j//32 for j in range(1,33)],*[2*P*j//128 for j in range(1,129)],*[P+200*j for j in range(-500,501)]})
def calculate(step):
    w=json.loads(Path('schedule32.json').read_text())
    r,t,p,S,ds,H,dh=get(32);P=r['horizon'];T=times(P)
    c=drift(32,1.,1.);out=[]
    for q in range(0,12,4):
        u,v,y=[x*w[q]['D']/c['phase'] for x in c['modal']]
        D2=2*u+c['beat']*w[q]['D']/c['phase']
        src=[2*u,-v-y]
        curr=[0j,0j];prior=0;val=[]
        for t in T:
            n=max(1,math.ceil((t-prior)/step))
            delta=(t-prior)/n
            for j in range(n):
                tau=prior+(j+.5)*delta-.5
                cube=(tau/P)**3
                curr[0]+=delta*cmath.exp(-1j*(ds*tau+(src[0]-D2)*cube))
                curr[1]+=delta*cmath.exp(-1j*(dh*tau+(src[1]-D2)*cube))
            rot=cmath.exp(-1j*D2*(t/P)**3)
            prior=t;val.append([rot*S*curr[0],rot*H*curr[1]])
        for z in w[q:q+4]:
            a,b,x,y=z['mix'];F=complex(*z['ref'])
            out.append([(a*a*s+b*b*complex(x,-y)*h)/F for s,h in val])
    return T,out
def width(T,v,P,epsilon=.001):
    j=T.index(P)
    if abs(v[j])>=epsilon:return None
    def root(d):
        u=j
        while 0<=u+d<len(T) and abs(v[u+d])<epsilon:u+=d
        x,y=abs(v[u]),abs(v[u+d])
        return T[u]+(T[u+d]-T[u])*(epsilon-x)/(y-x)
    lo=root(-1);hi=root(1)
    return lo,hi,hi-lo
if __name__=='__main__':
    T,F=calculate(50);_,B=calculate(100)
    P=T[-1]//2
    print(len(T),'convergence',max(abs(a-b) for x,y in zip(F,B) for a,b in zip(x,y)))
    for j in range(0,12,4):
        v=F[j];print(j,width(T,v,P),v[-1],v[T.index(P)])
    Path('forecast.json').write_text(json.dumps(dict(T=T,F=[[[z.real,z.imag] for z in row] for row in F]),indent=1)+'\n')
