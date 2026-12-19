"""Differential transport of an internal perturbation on the moving real carrier."""
from pathlib import Path
import json,tempfile,subprocess,os
src=r"""
#include <vector>
#include <array>
#include <complex>
#include <cmath>
#include <iostream>
#include <iomanip>
using namespace std;
using C=complex<double>;
const double pi=acos(-1.),dt=.2;
double force(double x){return x==0?0:x*(.1*log(x*x)-1.3);}
double osc(double t){
    int n=ceil(abs(t)*256)+1;
    double h=t/n,a=1,b=0;
    for(int i=0;i<n;i++){
        double k=force(a),l=force(a+h*b/2),m=force(a+h*(b+h*k/2)/2),p=force(a+h*(b+h*l/2));
        a+=h*(b+h*(k+l+m)/6);
        b+=h*(k+2*l+2*m+p)/6;
    }return a;
}
void solve(int m,int axis,bool twist,int prep,double eps,int ticks,bool carrier=true){
    int n=ticks>150?121:m+1,N=m*m*n,L=axis==0?m:n,M=N*5;
    const double B=2*pi/5, v=.4,g=1/sqrt(1-v*v),a=.1,b=(prep==2||prep==1&&twist)?sqrt(a*a+B*B/4):a,F=sqrt(1+2*b+a);
    auto id=[&](int x,int y,int w){return (((x+m)%m)*m+(y+m)%m)*n+(w+n)%n;};
    vector<array<int,6>> G(N);
    vector<double> u(N),old(N),f(N),cs(L),sn(L),ball(N),longx(N);
    vector<C> d(N),last(N),next(N),links(N);
    vector<array<int,2>> Y(N);
    vector<double> field(M),before(M),update(M);
    double dt2=dt*dt;
    vector<double> p0(L),p1(L);
    for(int j=0;j<L;j++){
        double x=remainder(j,L);
        p0[j]=osc(-g*v*x);
        p1[j]=osc(g*(-dt-v*x));
        cs[j]=cos(2*pi*j/L);sn[j]=sin(2*pi*j/L);
    }
    int seam=m/2-1;
    for(int i=0;i<m;i++)for(int j=0;j<m;j++)for(int k=0;k<n;k++){
        int l=id(i,j,k);
        G[l]={id(i+1,j,k),id(i-1,j,k),id(i,j+1,k),id(i,j-1,k),id(i,j,k+1),id(i,j,k-1)};
        Y[l]={twist?i%5:int(j==seam),twist?(5-i%5)%5:4*int((j+m-1)%m==seam)};
        links[l]=polar(1.,B*Y[l][0]);
        double x=remainder(i,m),y=remainder(j,m),w=remainder(k,n);
        int J=axis==0?i:k;double q=axis==0?x:w;
        longx[l]=J;ball[l]=x*x+y*y+w*w-q*q;
        auto base=[&](double t){return exp(-a*(ball[l]+pow(g*(q-v*t),2))/2)*(t==0?p0[J]:p1[J]);};
        u[l]=base(0);old[l]=base(-dt);
        auto init=[&](double t){
            if(prep==0)return C(base(t));
            double X=axis==0?g*(x-v*t):x,W=axis==2?g*(w-v*t):w;
            if(prep==3)return polar(exp(-.5*(sqrt(a*a+B*B/4)*(x*x+y*y)+a*w*w)),F*t-.5*B*x*y);
            double phase=F*g*(t-v*q);
            if(prep==2||prep==1&&twist)phase-=.5*B*(x+(axis==0?v*t:0))*y;
            return polar(exp(-.5*(b*(X*X+y*y)+a*W*W)),phase);
        };
        d[l]=init(0);last[l]=init(-dt);
        if(eps>0)for(int r=0;r<5;r++){
            C z=polar(1.,B*r);
            field[5*l+r]=(carrier?u[l]:0)+eps*real(d[l]*z);
            before[5*l+r]=(carrier?old[l]:0)+eps*real(last[l]*z);
        }
    }
    double X=0,Z=0;
    for(int t=0;t<=ticks;t++){
        for(int i=0;i<N;i++){
            auto P=G[i];
            double s=0;for(int q:P)s+=u[q];
            double h=log(max(1e-100,u[i]*u[i]));
            f[i]=2*u[i]-old[i]+.04*(s+(-7+.1*h)*u[i]);
            if(!eps){
                C sum=d[P[0]]+d[P[1]]+links[i]*d[P[2]]+conj(links[P[3]])*d[P[3]]+d[P[4]]+d[P[5]];
                next[i]=2.*d[i]-last[i]+.04*(sum+(-6.8+.1*h)*d[i]);
            }else for(int r=0;r<5;r++){
                double a=field[i*5+r];
                double nb=field[5*P[0]+r]+field[5*P[1]+r]+field[5*P[2]+(r+Y[i][0])%5]+field[5*P[3]+(r+Y[i][1])%5]+field[5*P[4]+r]+field[5*P[5]+r];
                update[5*i+r]=2*a-before[5*i+r]+.04*(nb+(-7+.1*log(max(1e-100,a*a)))*a);
            }
        }
        if(t%5==0){
            double A=0,D=0,M=0;
            for(int i=0;i<N;i++){
                double val=norm(C(u[i],(f[i]-old[i])/.4));
                A+=cs[longx[i]]*val;D+=sn[longx[i]]*val;M+=val;
            }
            X+=remainder(L*atan2(D,A)/(2*pi)-X,L);
            double U=0,V=0,R=0,core=0,home=0,u0=0,st=0,rho=0;
            C H=0,sproj=0,tproj=0;
            double ns=0;
            C root[5];for(int r=0;r<5;r++)root[r]=polar(1.,-B*r);
            for(int i=0;i<N;i++){
                double w=norm(C(u[i],(f[i]-old[i])/.4));
                double p=0;
                if(!eps)p=norm(d[i])+norm((next[i]-last[i])/.4);
                else{
                    double m1=0,m2=0;
                    for(int r=0;r<5;r++){m1+=field[5*i+r];m2+=update[5*i+r]-before[5*i+r];}
                    for(int r=0;r<5;r++)p+=norm(C(field[5*i+r]-.2*m1,(update[5*i+r]-before[5*i+r]-.2*m2)/.4));
                    p/=(2.5*eps*eps);
                }
                if(t==ticks && axis==2){
                    double xx=remainder(double(i/(n*m)),m),yy=remainder(double((i/n)%m),m),ww=remainder(longx[i]-X,L);
                    C s=polar(exp(-.5*(sqrt(a*a+B*B/4)*(xx*xx+yy*yy)+a*g*g*ww*ww)),.5*B*xx*yy+sqrt(1+2*sqrt(a*a+B*B/4)+a)*g*v*ww);
                    ns+=norm(s);
                    if(!eps){sproj+=s*d[i];tproj+=s*(next[i]-last[i])/.4;}
                    else for(int r=0;r<5;r++){sproj+=s*field[5*i+r]*root[r]/(2.5*eps);tproj+=s*(update[5*i+r]-before[5*i+r])*root[r]/eps;}
                }
                H+=p*C(cs[longx[i]],sn[longx[i]]);
                double b=ball[i]+pow(remainder(longx[i]-X,L),2);
                if(b<=25+1e-9){core+=p;u0+=w;}
                if(ball[i]+pow(remainder(longx[i],L),2)<=25+1e-9)home+=p;
                if(ball[i]+pow(remainder(longx[i]-.08*t,L),2)<=25+1e-9)st+=p;
                R+=b*p;U+=p;rho+=sqrt(p*w);
            }
            Z+=remainder(L*arg(H)/(2*pi)-Z,L);
            cout<<m<<" "<<axis<<" "<<twist<<" "<<prep<<" "<<eps<<" "<<carrier<<" "<<t<<" "<<X<<" "<<Z<<" "<<core/U<<" "<<st/U<<" "<<home/U<<" "<<u0/M<<" "<<sqrt(R/U)<<" "<<U<<" "<<abs(H)/U<<" "<<rho/sqrt(M*U)<<" "<<(ns>0?(norm(sproj)+norm(tproj))/(ns*U):-1.)<<"\n";
        }
        u.swap(old);u.swap(f);
        if(!eps){last.swap(d);d.swap(next);}
        else {field.swap(before);field.swap(update);}
    }
}
int main(){
    cout<<setprecision(15);
    for(int a:{0,2})for(bool t:{false,true})for(int p:{0,1})solve(30,a,t,p,0.,150);
    for(int a:{0,2})for(bool t:{false,true}){
        solve(30,a,t,1,.01,150);solve(30,a,t,1,.01,150,false);
    }
    for(int a:{0,2}){
        solve(30,a,false,2,.01,150);
        solve(30,a,true,1,.0001,150);
        solve(30,a,true,1,.04,150);
    }
    for(bool t:{false,true})for(bool car:{false,true})solve(20,2,t,2,.01,600,car);
    solve(20,2,true,1,0.,600);
    solve(20,2,true,3,.01,600);
    solve(20,2,true,0,.01,600);
    solve(20,2,false,1,.01,600);
    solve(30,2,true,1,.01,600);
}
"""
with tempfile.TemporaryDirectory() as d:
    exe=Path(d)/'carrier'
    subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O3','-x','c++','-','-o',exe],input=src,text=True,check=True)
    raw=subprocess.check_output([exe],text=True).splitlines()
fields='m axis twist prep eps carrier tick X Z core target home carrier_core rms strength coherence affinity projection'.split()
runs=[]
for row in raw:
    a=dict(zip(fields,map(float,row.split())))
    if a['tick']==0:runs.append(dict(trace=[]))
    runs[-1]['trace'].append(a)
for i,r in enumerate(runs):
    t=r['trace'];a=t[0];b=t[-1]
    r.update(gain=b['strength']/a['strength'],min_core=min(x['core'] for x in t),max_gain=max(x['strength']/a['strength'] for x in t))
    print(i,*(round(b[k],4) for k in ('axis','twist','prep','eps','carrier','tick','X','Z','core','target','home','coherence')),*(round(r[k],5) for k in ('gain','min_core','max_gain')))
assert len(runs)==31
assert runs[25]['min_core']>.96 and runs[24]['trace'][-1]['core']<.22
assert abs(runs[25]['trace'][-1]['core']-runs[26]['trace'][-1]['core'])<.001
assert runs[10]['trace'][-1]['core']<.005 and runs[14]['trace'][-1]['core']>.98
assert all(r['trace'][-1]['projection']<=1+1e-9 for r in runs)
for i in range(22,31):print('overlap',i,runs[i]['trace'][-1]['projection'])
Path(__file__).with_name('results.json').write_text(json.dumps(runs,indent=2)+'\n')
