"""Python 3 and C++17. Static, reciprocal spatial receivers."""
import subprocess, tempfile, os, math, cmath, json, random
from pathlib import Path
from itertools import product
cpp=r"""
#include <cstdio>
#include <cmath>
#include <vector>
#include <complex>
using namespace std;
using C=complex<double>;
int main(){
    int P,M,m,end,a,b,d,mask,spoof;
    double A,B,H,x,y,z,kappa,leak,alpha;
    while(scanf("%d%d%d%d%d%d%d%d%d%lf%lf%lf%lf%lf%lf%lf%lf%lf",&P,&M,&m,&end,&a,&b,&d,&mask,&spoof,&A,&B,&H,&x,&y,&z,&kappa,&leak,&alpha)==18){
        int S=M*M*M,N=S*P;
        vector<C> u(N),prev(N),f(N),Y(S),Z(S),R(P),old(P),F(P),L(P*P),temp(P),out(P);
        vector<double> W(P);
        vector<int> neigh(6*S);
        double dt=1./m,k=P*P/144.,pi=acos(-1.);
        for(int j=0;j<P;j++){
            for(int l=0;l<P;l++)L[l*P+j]=polar(1.,2*pi*j*l/P);
            W[j]=1.3+2*pow(sin(pi/M),2)+4*k*pow(sin(pi*j/P),2);
        }
        for(int i=0;i<S;i++){
            int dx=i%M,dy=i/M%M,dz=i/M/M;
            double X=dx*2*pi/M,Q=dy*2*pi/M,V=dz*2*pi/M;
            Z[i]=polar(1.,V);
            Y[i]=(polar(1.,X+Q)+leak*Z[i])/sqrt(1+leak*leak);
            for(int l=0,h=1;l<3;l++,h*=M){
                int t=i/h%M;
                neigh[i*6+2*l]=(i+(t? -1:M-1)*h)*P;
                neigh[i*6+2*l+1]=(i+(t==M-1?1-M:1)*h)*P;
            }
            for(int j=0;j<P;j++){
                u[i*P+j]=C(mask&8?1.:0.)+(mask&1?A:0.)*polar(1.,X+x)*L[((a+P)%P)*P+j]
                 +(mask&2?B:0.)*polar(1.,Q+y)*L[((b+P)%P)*P+j]+(mask&4?H:0.)*polar(1.,(spoof?X+Q:V)+z)*L[((d+P)%P)*P+j];
            }
        }
        double e0=0,drift=0;
        for(int t=0;t<=end;t++){
            fill(temp.begin(),temp.end(),C{});
            for(int i=0;i<S;i++){
                C q=conj(Y[i])/double(S);
                for(int j=0;j<P;j++)temp[j]+=q*u[i*P+j];
            }
            fill(out.begin(),out.end(),C{});
            for(int l=0;l<P;l++){
                C p=0;
                for(int j=0;j<P;j++){
                    p+=temp[j]*conj(L[l*P+j]);
                    out[j]+=R[l]*L[l*P+j];
                }
                F[l]=-W[l]*R[l]+kappa*p/double(P);
            }
            double E=0;
            bool measure=(t==0||t==end||t%m==0);
            for(int i=0;i<S;i++)for(int j=0;j<P;j++){
                int q=i*P+j;
                C v=u[q],du=u[q+(j==P-1?1-P:1)]-v;
                double r=norm(v),mass=1.3-alpha*log(max(r,1.e-200));
                C lap=k*(du+u[q+(j==0?P-1:-1)]-v);
                double edges=0;
                for(int l=0;l<3;l++){
                    C b=u[neigh[6*i+2*l+1]+j]-v;
                    double c=l==2?.5:.25;
                    lap+=c*(b+u[neigh[6*i+2*l]+j]-v);
                    if(measure)edges+=c*norm(b);
                }
                f[q]=lap-mass*v+kappa*Y[i]*out[j];
                if(!t)prev[q]=v*C(1,-sqrt(1.3)*dt)+.5*dt*dt*f[q];
                if(measure)E+=(norm((v-prev[q])/dt+.5*dt*f[q])+k*norm(du)+edges+(mass+alpha)*r-2*kappa*real(conj(v)*Y[i]*out[j]))/(2*N);
            }
            for(int l=0;l<P;l++){
                if(!t)old[l]=.5*dt*dt*F[l];
                C vel=(R[l]-old[l])/dt+.5*dt*F[l];
                if(measure)E+=.5*(W[l]*norm(R[l])+norm(vel));
                if(t==end)printf("%.15g %.15g %.15g %.15g ",R[l].real(),R[l].imag(),vel.real(),vel.imag());
            }
            if(!t)e0=E;
            if(measure)drift=max(drift,abs(E/e0-1));
            if(t==end){printf("%.15g\n",drift);break;}
            for(int q=0;q<N;q++)prev[q]=2.*u[q]-prev[q]+dt*dt*f[q];
            for(int l=0;l<P;l++)old[l]=2.*R[l]-old[l]+dt*dt*F[l];
            u.swap(prev);R.swap(old);
        }
    }
}"""
tmp=tempfile.TemporaryDirectory()
exe=Path(tmp.name)/"solver"
subprocess.run([os.environ.get('CXX','c++'),'-O3','-std=c++17','-x','c++','-','-o',exe],input=cpp,text=True,check=True)
def config(a,b,d,phase=(0.,0.,0.),P=24,M=5,m=16,T=3,mask=15,spoof=0,A=.22,B=.22,H=.22,kappa=.1,leak=0,alpha=.1):
    return P,M,m,round(T*m),a,b,d,mask,spoof,A,B,H,*phase,kappa,leak,alpha
def run(jobs):
    raw=subprocess.check_output([exe],input=''.join(' '.join(map(str,q))+'\n' for q in jobs),text=True)
    return [list(map(float,s.split())) for s in raw.splitlines()]
def freq(P,M,l):
    return math.sqrt(1.3+2*math.sin(math.pi/M)**2+4*(P/12*math.sin(math.pi*l/P))**2)
def energies(cfg,row):
    return [.5*(freq(*cfg[:2],l)**2*(row[4*l]**2+row[4*l+1]**2)+row[4*l+2]**2+row[4*l+3]**2) for l in range(cfg[0])]
seed=83451
rng=random.Random(seed)
def phases():return tuple(rng.random()*math.tau for _ in range(3))
threshold=1e-8
def make(labs,**kw):
    return [config(a,b,d,ph,T=4,**kw) for a,b,d,ph in labs]
def measure(jobs):
    raw=run(jobs)
    scores=[energies(c,r) for c,r in zip(jobs,raw)]
    winners=[s.index(max(s)) if max(s)>threshold else None for s in scores]
    q=[(j[4]+j[5])%j[0] for j in jobs]
    direct=[j[6]%j[0] for j in jobs]
    want=[e[x] for e,x in zip(scores,q)]
    return dict(n=len(jobs),correct=sum(x==y for x,y in zip(winners,q)),direct=sum(x==y for x,y in zip(winners,direct)),accepted=sum(x!=None for x in winners),want=want,
                min_target=min(want),max_target=max(want),max_energy=max(map(max,scores)),max_drift=max(r[-1] for r in raw),max_other=max(max(v for i,v in enumerate(e) if i!=x) for e,x in zip(scores,q))),raw
def noise(jobs,rows,reps=100):
    rng=random.Random(9531)
    table=[]
    for s in [1e-5,3e-5,1e-4,3e-4]:
        # Independent errors on each real quadrature of omega R and dR/dt.
        good=accepted=empty=0
        t=max(threshold,18*s*s)
        for cfg,row in zip(jobs,rows):
            for _ in range(reps):
                vals=[]
                for l in range(cfg[0]):
                    w=freq(*cfg[:2],l)
                    vals.append(.5*sum((row[4*l+i]*(w if i<2 else 1)+rng.gauss(0,s))**2 for i in range(4)))
                if max(vals)>t:
                    accepted+=1
                    good+=vals.index(max(vals))==(cfg[4]+cfg[5])%cfg[0]
        n=len(jobs)*reps
        q=t/s**2
        table.append(dict(sigma=s,threshold=t,correct=good/n,accepted=accepted/n,empty_prediction=-math.expm1(jobs[0][0]*math.log1p(-(1+q)*math.exp(-q)))))
    return table
same=[(a,b,a+b,phases()) for a,b in product(range(-3,4),repeat=2)]
blind=[(a,b,rng.choice([x for x in range(-10,11) if x!=a+b]),phases()) for a,b in product(range(-5,6),repeat=2)]
tests={}
def check(name,labs,**kw):
    jobs=make(labs,**kw)
    res,raw=measure(jobs)
    tests[name]=res
    print(name,{k:v for k,v in res.items() if k!='want'},flush=True)
    return raw
same_data=check("same",same)
blind_data=check("blind",blind)
check("no_extra",same,mask=11)
check("no_A",same[::3],mask=14)
check("no_B",same[::3],mask=13)
check("no_reference",same[::3],mask=7)
check("linear",same[::3],alpha=0.)
check("direct_only",same,mask=12)
check("direct_in_tag",same,mask=12,spoof=1)
check("equal_coupling",blind,leak=1)
check("equal_direct_only",same,mask=12,leak=1)
for e in (.001,.003,.01,.03,.1):check('leak_'+str(e),blind[::2],leak=e)
check('stronger',blind[::3],H=.45)
check('same_shifted',[(a,b,d,tuple(ph[i]+math.tau*(v/5+r*7/24) for i,(v,r) in enumerate(zip((1,2,4),(a,b,d))))) for a,b,d,ph in same])
for m in (32,64):check('m'+str(m),same[::6],m=m)
check('p48',same[::6],m=32,P=48)
check('M7',same[::6],m=24,M=7)
exact=[(a,b,a+b,p) for a,b,d,p in blind]
check('matched',exact,M=11,P=11)
check('different_tag_direct',blind[::4],mask=12,leak=.01)
def reldiff(v,w):
    return max(abs(x/y-1) for x,y in zip(v,w))
invariance=reldiff(tests['same_shifted']['want'],tests['same']['want'])
direct_ratio=min(a/b for a,b in zip(tests['direct_in_tag']['want'],tests['same']['want']))
noise_data=noise(make(same),same_data)
print(invariance,direct_ratio,noise_data,flush=True)
assert tests["same"]["correct"]==49 and tests["blind"]["correct"]==121
assert tests["direct_only"]["accepted"]==0 and tests["equal_coupling"]["direct"]==121
assert tests["matched"]["max_other"]<1e-25 and invariance<1.e-10
out=dict(seed=seed,same=same,blind=blind,threshold=threshold,tests=tests,invariance=invariance,min_direct_ratio=direct_ratio,noise=noise_data)
Path(__file__).with_name("results.json").write_text(json.dumps(out,indent=2)+'\n')
