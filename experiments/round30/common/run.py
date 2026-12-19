"""Comparing a fourth-order spatial Laplacian with nearest neighbors."""
from pathlib import Path
from math import sqrt,pi
import os,tempfile,subprocess,json
src=r"""
#include <vector>
#include <cmath>
#include <complex>
#include <iostream>
#include <iomanip>
using namespace std;
using C=complex<double>;
using F=vector<C>;
void test(int m,int r,double v,int div,int order){
    bool corrected=false;double b4=order==4?1./12:0;double h=1./m,pi=acos(-1.),ga=1/sqrt(1-v*v),dt=h/div;
    const int n=72*m+1;
    double a=.1,om=sqrt(1+3*a+pow(2*m*m*sin(pi*r/(12*m*m)),2));
    double q=h*ga*v*om;
    F x(n),p(n),y(n),z(n),u(n),w(n),S(n),T(n);
    auto rhs=[&](const F& f,int i){
        C bih=f[i-2]+f[i+2]-4.*(f[i-1]+f[i+1])+6.*f[i];
        return (f[i-1]+f[i+1]-2.*f[i]-b4*bih)*(1./(h*h))-(om*om-a-a*log(max(1e-110,norm(f[i]))))*f[i];
    };
    double omLab=corrected?sqrt(om*om+4*sin(q/2)*sin(q/2)/(h*h)):om*ga;
    double packetv=corrected?sin(q)/(h*omLab):v;
    for(int i=2;i<n-2;i++){
        double d=(i-n/2)*h;
        x[i]=exp(C(-a*ga*ga*d*d/2,-q*d/h));
        p[i]=C(a*ga*ga*packetv*d,omLab)*x[i];
    }
    auto energy=[&](){
        double e=0;
        for(int i=1;i<n;i++)e+=norm(p[i])+norm(x[i]-x[i-1])/(h*h)+(om*om-a*log(max(1e-110,norm(x[i]))))*norm(x[i]);
        for(int i=1;i<n-1;i++)e+=b4*norm(x[i-1]+x[i+1]-2.*x[i])/(h*h);
        return e;
    };
    double initial=energy(),phase=0,X0=0,prev=0,low=1,lowest=1,X=0,width=0;
    for(int j=0;j<=8*m*div;j++){
        if(j%(div/4)==0){
            C s=0;
            double M=0,M1=0,M2=0,intens=0;
            for(int i=1;i<n;i++){
                double l=(i-n/2)*h;
                double charge=imag(conj(x[i])*p[i]); M+=charge;M1+=l*charge;M2+=l*l*charge;
                s+=x[i]*conj(x[i-1]);intens+=norm(x[i]);
            }
            X=M1/M;
            width=sqrt(M2/M-X*X);
            double g=arg(s);low=min(low,abs(s)/intens);
            C A=0;
            for(int i=1;i<n;i++) A+=x[i]*abs(x[i])*polar(1.,-g*((i-n/2)-X/h));
            double t=arg(A);
            lowest=min(lowest,abs(A)/intens);
            if(j==0)X0=X;
            else phase+=remainder(t-prev,2*pi);
            prev=t;
        }
        if(j==8*m*div)break;
        y=x;z=p;
        for(int l=0;l<4;l++){
            const double b=(l==1||l==2)?2.:1.;
            for(int i=2;i<n-2;i++){
                C R=rhs(y,i);
                if(l==0){S[i]=z[i];T[i]=R;}
                else {S[i]+=b*z[i];T[i]+=b*R;}
                if(l<3){u[i]=x[i]+(l<2?.5:1.)*dt*z[i];w[i]=p[i]+(l<2?.5:1.)*dt*R;}
                else {x[i]+=dt/6*S[i];p[i]+=dt/6*T[i];}
            }
            swap(y,u);swap(z,w);
        }
    }
    cout<<order<<" "<<m<<" "<<r<<" "<<v<<" "<<(corrected?-div:div)<<" "<<om<<" "<<q<<" "<<(X-X0)/8<<" "<<phase/8<<" "<<width<<" "<<low<<" "<<lowest<<" "<<energy()/initial-1<<"\n";
}
int main(){
    cout<<setprecision(17);
    for(int o:{2,4})for(int m:{2,4,8,16})for(int r:{0,3}){
        test(m,r,0,m<8?32:16,o);
        test(m,r,.8,m<8?32:16,o);
        if(o==4&&m==16)test(m,r,.8,32,o);
    }
}
"""
def run(code,inp=''):
    with tempfile.TemporaryDirectory() as d:
        exe=Path(d)/'experiment'
        subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O3','-x','c++','-','-o',exe],input=code,text=True,check=True)
        return subprocess.check_output([exe],input=inp,text=True).splitlines()
rows=[dict(zip('order m r launch div omega q speed frequency width coherence phase_strength energy_change'.split(),map(float,line.split()))) for line in run(src)]
for e in rows:
    e['R']=e['frequency']/next(x['frequency'] for x in rows if not x['launch'] and (x['order'],x['m'],x['r'])==(e['order'],e['m'],e['r']))
    e['clock_error']=e['R']-sqrt(1-e['speed']**2)
    if e['launch']:print(e['order'],e['m'],e['r'],e['speed'],e['R'],e['clock_error'])
signal=r"""
#include <cmath>
#include <vector>
#include <iostream>
#include <iomanip>
#include <complex>
using namespace std;
using C=complex<double>;
double peak(int o,double h,double v,double R,double d,double carrier,int n){
    double pi=acos(-1.),b=o==2?0:1./3;
    auto omega=[=](double k){
        double a=sin(h*k/2);
        return 2*a/h*sqrt(1+b*a*a);
    };
    auto group=[=](double k){
        double a=sin(h*k/2);
        return cos(h*k/2)*(1+2*b*a*a)/sqrt(1+b*a*a);
    };
    double lo=0.,hi=pi/h;
    for(int i=0;i<65;i++){
        double k=(lo+hi)/2;
        if(group(k)>v)lo=k;else hi=k;
    }
    double cut=hi;
    vector<double> ks,fs,ws;
    for(int j=-8*n;j<=8*n;j++){
        double z=double(j)/n;
        double f=R*(carrier+.018*z);
        if(abs(f)>omega(cut)-v*cut)throw 1;
        lo=-cut;hi=cut;
        for(int i=0;i<64;i++){
            double k=(lo+hi)/2;
            if(omega(k)-v*k<f)lo=k;else hi=k;
        }
        ks.push_back((lo+hi)/2);fs.push_back(f);ws.push_back(exp(-z*z/2));
    }
    vector<C> a,step;
    for(int i=0;i<ks.size();i++){
        a.push_back(polar(ws[i],ks[i]*d));
        step.push_back(polar(1.,-fs[i]));
    }
    int best=0;
    double score=0;
    for(int j=0;j<=800;j++){
        C sum=0;
        for(int i=0;i<a.size();i++){
            sum+=a[i];a[i]*=step[i];
        }
        if(norm(sum)>score){score=norm(sum);best=j;}
    }
    if(best==0||best==800)throw 2;
    auto derivative=[&](double t){
        C sum=0,u=0;
        for(int i=0;i<a.size();i++){
            auto z=polar(ws[i],ks[i]*d-fs[i]*t);
            sum+=z;u+=z*fs[i];
        }
        return imag(conj(sum)*u);
    };
    lo=best-1;hi=best+1;
    if(derivative(lo)<0||derivative(hi)>0)throw 3;
    for(int i=0;i<48;i++){
        double t=(lo+hi)/2;
        if(derivative(t)>0)lo=t;else hi=t;
    }
    return (lo+hi)/2;
}
int main(){
    int o,n;double h,v,R;
    cout<<setprecision(17);
    while(cin>>o>>h>>v>>R>>n){
        double f=peak(o,h,v,R,72,0,n),b=peak(o,h,-v,R,72,0,n);
        double rho=R*(f+b)/144;
        cout<<f<<" "<<b;
        for(double c:{0.,.3,.45})for(double s:{1.,-1.})cout<<" "<<peak(o,h,s*v,R,180/rho,c,n);
        cout<<"\n";
    }
}
"""
args=[]
for ci,e in enumerate(rows):
    if (e["div"]==32 and e["m"]==16) or (not e['launch'] and e['r']):continue
    for order in [2,4]:
        for n in ([16,32] if e['m'] in (2,16) and order==e['order'] else [16]):
            args.append((ci,order,n))
inp=''.join(f"{o} {1/rows[i]['m']} {rows[i]['speed']} {rows[i]['R']} {n}\n" for i,o,n in args)
rays=run(signal,inp);assert len(rays)==len(args)
out=[];stat={}
for (i,o,n),line in zip(args,rays):
    e=rows[i];R=e['R'];v=e['speed'];m=e['m']
    f,b,*links=map(float,line.split())
    delta=R*(b-f)/144
    ratio_moving=1/(R-delta*v)
    times=[sum(links[j:j+2]) for j in range(0,6,2)]
    if not e['launch']:stat[m,o]=times
    ref=stat[m,o]
    x=dict(clock_index=i,signal_order=o,clock_order=e['order'],n=n,r=e['r'],launch=e['launch'],h=1/m,
       f=f,b=b,links=links,ratio_moving=ratio_moving,reciprocity=abs(R-ratio_moving),
       ratio03=(times[0]/times[1])/(ref[0]/ref[1])-1,ratio045=(times[0]/times[2])/(ref[0]/ref[2])-1)
    out.append(x)
for c in (2,4):
    for o in (2,4):
        for m in (2,4,8,16):
            a=[x for x in out if x['clock_order']==c and x['signal_order']==o and x['launch'] and x['n']==16 and x['h']==1/m]
            print(c,o,m,*(max(abs(z[q]) for z in a) for q in ('reciprocity','ratio03','ratio045')))
print('quad',max(abs(x[f]-y[f]) for x,y in zip(out,out[1:]) if y['n']==32 for f in ('reciprocity','ratio03','ratio045')))
print('step',max(abs(x['R']-y['R']) for x,y in zip(rows,rows[1:]) if y["div"]==32 and y["m"]==16))
import math
corner=[]
for q in [pi/2,.8*pi,.95*pi,pi]:
    z=math.sin(q/2)**2
    for b in (0,1/3):
        group=math.cos(q/2)*(1+2*b*z)/math.sqrt(1+b*z)
        corner.append(dict(order=4 if b else 2,q=q,group=group,diagonal_component=group/sqrt(3),phase=2*math.sqrt(z*(1+b*z))/q))
print('high',corner)
assert max(abs(x['energy_change']) for x in rows)<1e-6
assert max(abs(x['R']-y['R']) for x,y in zip(rows,rows[1:]) if y["div"]==32 and y["m"]==16)<1e-9
assert max(abs(x[f]-y[f]) for x,y in zip(out,out[1:]) if y['n']==32 for f in ('reciprocity','ratio03','ratio045'))<1e-11
both=[x for x in out if x['clock_order']==x['signal_order']==4 and x['launch'] and x['n']==16]
for f in ('reciprocity','ratio03','ratio045'):
    ratio=max(abs(e[f]) for e in both if e['h']==1/8)/max(abs(e[f]) for e in both if e['h']==1/16)
    assert 15<ratio<17
print('drift',max(abs(x['energy_change']) for x in rows),len(rows),len(out))
Path(__file__).with_name('results.json').write_text(json.dumps(dict(clocks=rows,links=out,corner=corner),indent=2)+'\n')
