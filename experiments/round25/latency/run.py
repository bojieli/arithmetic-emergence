"""Single spatial site, phase-cycled rotor. Only local records leave the solver."""
import subprocess, tempfile, json, cmath, math, random
from pathlib import Path
cpp=r"""
#include <iostream>
#include <iomanip>
#include <cmath>
#include <complex>
using namespace std;
using Z=complex<double>;
int main(){
 const int n=48;
 double h=12./n,pi=acos(-1.),O=sqrt(1.3);
 Z I(0,1);
 int r,s,d;double e;
 while(cin>>r>>s>>d>>e){
 Z trace[481]={};
 for(int x=0;x<4;x++)for(int y=0;y<4;y++){
 Z u[n],p[n];
 for(int j=0;j<n;j++){
 u[j]=1;p[j]=0;
 for(int m=0;m<2;m++){
 int k=m?s:r;
 double K=pow(2*sin(pi*k/n)/h,2),v=sqrt(K*(K-.2)/(K+2.5+sqrt(6.25+5.2*K)));
 double B=.1/(K-v*v+2*O*v-.1);
 Z f=exp(I*(2*pi*j*k/n+pi*(m?y:x)/2));
 u[j]+=e*(f+B*conj(f));p[j]+=I*v*e*(f-B*conj(f));}
 p[j]+=I*O*u[j];}
 auto kick=[&](double dt){for(int j=0;j<n;j++)
 p[j]+=dt*((u[(j+1)%n]+u[(j+n-1)%n]-2.*u[j])/(h*h)+(.1*log(norm(u[j]))-1.3)*u[j]);};
 auto drift=[&](double dt){for(int j=0;j<n;j++)u[j]+=dt*p[j];};
 double A=1./(2-cbrt(2.))/d,B=1./d-2*A;
 for(int t=0;t<=120*d;t++){
 if(t%(d/4)==0)trace[t/(d/4)]+=u[0]*exp(-I*(O*t/d+pi*(x+y)/2))/(16*e*e);
 if(t==120*d)break;
 kick(A/2);drift(A);kick((A+B)/2);drift(B);kick((A+B)/2);drift(A);kick(A/2);
 }}
 for(auto z:trace)cout<<setprecision(15)<<real(z)<<" "<<imag(z)<<"\n";
 }}
"""
def nu(k):
    K=(8*math.sin(math.pi*k/48))**2
    return math.sqrt(K*(K-.2)/(K+2.5+math.sqrt(6.25+5.2*K)))
pairs=[(i,j) for i in range(1,6) for j in range(i+1,6)]
cfg=[(*p,32,.02) for p in pairs]+[(-1,-4,32,.02),(1,4,64,.02),(1,4,32,.01)]
with tempfile.TemporaryDirectory() as tmp:
    exe=tmp+'/sim'
    subprocess.run(['c++','-O3','-std=c++17','-x','c++','-','-o',exe],input=cpp,text=True,check=True)
    data=subprocess.check_output([exe],input=''.join('%d %d %d %s\n'%c for c in cfg),text=True)
records=[complex(*map(float,l.split())) for l in data.splitlines()]
assert len(records)==481*len(cfg)
traces=[records[i:i+481] for i in range(0,len(records),481)]
def relative(a,b):
    return math.sqrt(sum(abs(x-y)**2 for x,y in zip(a,b))/sum(abs(x)**2 for x in a))
errors={name:relative(traces[2],t) for name,t in zip(['reflection','half_step','half_amplitude'],traces[-3:])}
assert errors['reflection']<1e-7
print(errors)
rng=random.Random(3827)
tests=[]
for T in (4,16,120):
    n=T*4+1
    drive=[nu(i)+nu(j) for i,j in pairs]
    free=[nu(k) for k in range(3,10)]
    lines=[[cmath.exp(-1j*f*j/4) for j in range(n)] for f in drive+free]
    def proj(y):
        return [sum(a*b for a,b in zip(y,g))/n for g in lines]
    comb=[]
    for a,(i,j) in enumerate(pairs):
        b=i+j+7
        c=proj([x.conjugate() for x in lines[a]])[b]
        comb.append((a,b,c,1-abs(c)**2))
    allcomb=[]
    for a in range(10):
        cor=proj([x.conjugate() for x in lines[a]])
        for b in range(10,17):
            c=cor[b]
            allcomb.append((a,b,c,1-abs(c)**2))
    def score(y,truth,sd):
        z=proj(y)
        power=[abs(x)**2 for x in z]
        fits=[power[a]+abs(z[b]-c*z[a])**2/den for a,b,c,den in comb]
        best=max(range(10),key=fits.__getitem__)
        winner=max(range(10,17),key=power.__getitem__)-7
        full=max(fits)
        strong=(full-max(power))*n>36*sd**2
        options=[power[a]+abs(z[b]-c*z[a])**2/den for a,b,c,den in allcomb]
        top=max(range(len(options)),key=options.__getitem__)
        decoded=allcomb[top][1]-7
        detected=(options[top]-max(power))*n>36*sd**2
        return (winner==truth,best==idx,sum(pairs[best])==truth,strong,strong and sum(pairs[best])==truth,decoded==truth,detected,detected and decoded==truth)
    for sd in (0,.0025,.01):
        reps=50 if sd else 1
        for control in (False,True):
            counts=[0]*8
            for idx,(i,j) in enumerate(pairs):
                signal=traces[idx][:n]
                if control:
                    rms=math.sqrt(sum(abs(x)**2 for x in signal)/n)
                    signal=[rms*x.conjugate() for x in lines[idx]]
                for _ in range(reps):
                    y=[x+sd*complex(rng.gauss(0,1),rng.gauss(0,1)) for x in signal]
                    v=score(y,i+j,sd)
                    counts=[a+b for a,b in zip(counts,v)]
            if sd or not control:
                tests.append(dict(window=T,sd=sd,forcing_only=control,trials=reps*10,counts=counts))
                print(tests[-1])
out=dict(checks=errors,pairs=pairs,drive=drive,free=free,tests=tests,
    columns=['nearest_free','pair','sum','two_line_detection','detected_correct_sum','unrestricted_sum','unrestricted_detection','unrestricted_detected_correct_sum'])
Path(__file__).with_name('results.json').write_text(json.dumps(out,indent=2)+'\n')
