"""Intervene on XY commutation with the pulse, time update and detector fixed."""
from pathlib import Path
import tempfile,subprocess,os,json,math
src=r"""
#include <vector>
#include <array>
#include <iostream>
#include <cmath>
#include <iomanip>
using namespace std;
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
double wrap(double x,int n){return remainder(x,double(n));}
void solve(int m,int n,int axis,double v,double eps,int twist,bool linear,int ticks,double scale=1.){
    int N=m*m*n*5;
    auto id=[&](int x,int y,int w,int z){return ((((x+m)%m)*m+(y+m)%m)*n+(w+n)%n)*5+(z+5*m)%5;};
    vector<array<int,6>> G(N);
    vector<double> u(N),old(N),f(N);
    int L=axis==2?n:m;
    double g=1/sqrt(1-v*v);
    vector<double> p0(L),p1(L),cs(L),sn(L);
    for(int i=0;i<L;i++){
        double a=wrap(i,L); if(v<0&&i*2==L)a=-a;
        p0[i]=osc(-g*v*a);
        p1[i]=osc(g*(-dt-v*a));
        cs[i]=cos(2*pi*i/L);sn[i]=sin(2*pi*i/L);
    }
    for(int x=0;x<m;x++)for(int y=0;y<m;y++)for(int w=0;w<n;w++)for(int z=0;z<5;z++){
        int i=id(x,y,w,z);
        int j=twist==1?x:twist==2?((x%5==0)?0:1):twist==3?1:0;
        G[i]={id(x+1,y,w,z),id(x-1,y,w,z),id(x,y+1,w,z+j),id(x,y-1,w,z-j),id(x,y,w+1,z),id(x,y,w-1,z)};
        int d=axis==0?x:axis==1?y:w;
        double b=wrap(d,L); if(v<0&&d*2==L)b=-b;
        auto sq=[](double x){return x*x;};
        double r2=sq(wrap(x,m))+sq(wrap(y,m))+sq(wrap(w,n))-b*b;
        // One real envelope with a local residue excess, no Fourier projection.
        double weight=scale*(1.+eps*((z==0?5.:0.)-1));
        u[i]=weight*p0[d]*exp(-.05*(r2+sq(g*b)));
        old[i]=weight*p1[d]*exp(-.05*(r2+sq(g*(b+v*dt))));
    }
    double X=0,meanX=0;
    for(int t=0;t<=ticks;t++){
        for(int i=0;i<N;i++){
            double a=u[i],s=0;for(auto k:G[i])s+=u[k];
            f[i]=2*a-old[i]+.04*(s-7*a+(linear||a==0.?0.:.1*a*log(a*a)));
        }
        if(t%5==0){
            double C=0,S=0,cur=0,sgi=0,e=0,u2=0,diff=0,M=0,peak=0;
            for(int j=0;j<N;j+=5){
                int d=axis==0?j/(5*m*n):axis==1?j/(n*5)%m:j/5%n;
                double b=0,sum=0,rate=0;
                for(int i=j;i<j+5;i++){
                    double a=u[i],p=(f[i]-old[i])/.4;
                    sum+=a;rate+=p; b+=a*a+p*p;
                    peak=max(peak,abs(a));
                    double grad=0;for(auto k:G[i])grad+=(u[k]-a)*(u[k]-a);
                    e+=.5*(p*p+.5*grad+(linear||a==0?1:1.1-.1*log(a*a))*a*a);
                }
                C+=cs[d]*b; S+=sn[d]*b;
                double mass=(sum*sum+rate*rate)/5;
                cur+=cs[d]*mass;sgi+=sn[d]*mass;
                diff+=b-mass;M+=b;
            }
            double xc=L*atan2(S,C)/(2*pi);
            X+=wrap(xc-X,L);meanX+=wrap(L*atan2(sgi,cur)/(2*pi)-meanX,L);
            double core=0,target=0,R=0,res=0;
            for(int j=0;j<N;j+=5){
                int x=j/(5*m*n),y=j/(5*n)%m,w=j/5%n;
                int d=axis==0?x:axis==1?y:w;
                auto sq=[](double a){return a*a;};
                double tr=sq(wrap(x,m))+sq(wrap(y,m))+sq(wrap(w,n))-sq(wrap(d,L));
                double r2=tr+sq(wrap(d-X,L)),b=0;
                double U=0,P=0;for(int i=j;i<j+5;i++){b+=sq(u[i])+sq((f[i]-old[i])/.4);U+=u[i];P+=(f[i]-old[i])/.4;}
                if(r2<=25+1e-10)core+=b;
                if(tr+sq(wrap(d-v*t*dt,L))<=25+1e-10){target+=b;res+=b-(U*U+P*P)/5;}
                R+=r2*b;
            }
            cout<<m<<" "<<n<<" "<<axis<<" "<<v<<" "<<eps<<" "<<scale<<" "<<twist<<" "<<meanX<<" "<<(target-res)/(M-diff)<<" "<<linear<<" "<<t<<" "<<X<<" "<<hypot(C,S)/M<<" "<<core/M<<" "<<target/M<<" "<<sqrt(R/M)<<" "<<diff/M<<" "<<e<<" "<<res/M<<" "<<peak<<"\n";
        }
        old.swap(u);u.swap(f);
    }
}
int main(){
    cout<<setprecision(16);
    for(int a:{0,2})for(double ep:{0.,.005,.01,.02,.04,.08,.16,.32,1.})for(int twist:{0,1})
        solve(30,31,a,.4,ep,twist,false,150);
    for(int a:{0,2})for(double ep:{.08,1.})for(int twist:{2,3})
        solve(30,31,a,.4,ep,twist,false,150);
    for(int a:{0,2})for(int twist:{0,1}){
        solve(30,31,a,.4,.08,twist,true,150);
        solve(40,41,a,.4,.08,twist,false,150);
    }
    for(int a:{0,2})for(double ep:{.08,.32,1.})for(int twist:{0,1})
        solve(30,31,a,.4,ep,twist,false,150,1/sqrt(1+4*ep*ep));
    for(int a:{0,2})for(int twist:{0,1})
        solve(30,31,a,.4,1,twist,false,150,.2);
}
"""
with tempfile.TemporaryDirectory() as d:
    exe=Path(d)/'packet'
    subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O3','-x','c++','-','-o',exe],input=src,text=True,check=True)
    raw=subprocess.check_output([exe],text=True).splitlines()
fields='m n axis v eps scale twist meanX mean_target linear tick center coherence core target width contrast energy residue_target peak'.split()
runs=[]
for line in raw:
    q=dict(zip(fields,map(float,line.split())))
    if q['tick']==0:runs.append(dict(trace=[]))
    runs[-1]['trace'].append(q)
for i,r in enumerate(runs):
    t=r['trace'];a=t[0];b=t[-1]
    r.update(speed=(b['center']-a['center'])/(.2*b['tick']),max_drift=max(abs(u['energy']/a['energy']-1) for u in t),
             min_core=min(u['core'] for u in t),min_coherence=min(u['coherence'] for u in t),max_peak=max(u['peak'] for u in t))
assert len(runs)==68
pairs=[]
for i,r in enumerate(runs):
    a=r['trace'][-1]
    if a['twist']!=1:continue
    for j,s in enumerate(runs):
        b=s['trace'][-1]
        if b['twist']==1 or any(a[k]!=b[k] for k in ('m','axis','eps','linear','scale')):continue
        metrics=['target','core','center','contrast','mean_target','meanX']
        d={k:a[k]-b[k] for k in metrics}
        d.update(arithmetic_index=i,control_index=j,max_mean_center_change=max(abs(x['meanX']-y['meanX']) for x,y in zip(r['trace'],s['trace'])),initial_energy_ratio=r['trace'][0]['energy']/s['trace'][0]['energy'])
        pairs.append(d)
        if not a['eps']:assert all(x['center']==y['center'] and x['target']==y['target'] for x,y in zip(r['trace'],s['trace']))
        if a['linear']:assert d['max_mean_center_change']<1e-11
        if b['twist']==2:assert abs(d['initial_energy_ratio']-1)<1e-12
        if a['eps']==.08 and b['twist']==0 and not a['linear']:assert d['target']<0.
        if i>51 or a['eps']==.08:print(i,j,a['target'],b['target'],d['meanX'],d['max_mean_center_change'])
print('peak/drift',max(x['max_peak'] for x in runs),max(x['max_drift'] for x in runs))
Path(__file__).with_name('results.json').write_text(json.dumps(dict(runs=runs,pairs=pairs),indent=2)+'\n')
