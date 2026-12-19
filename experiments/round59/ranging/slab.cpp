// R52 real logarithmic update in its exact neutral W sector. CPU only.
#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <complex>
#include <iostream>
#include <iomanip>
#include <random>
#include <vector>
using namespace std;
constexpr int N=3200,T=500;
constexpr double H=.5,h=.1,dt=.1,C2=1+.01*H*H;
using Vec=vector<double>;
const double pi=acos(-1.);
int wrap(int j){return (j+N)%N;}
double logterm(double x){return .1*log(max(x*x,1e-100));}
double osc(double t){
    int m=1+int(abs(t)*256);
    double d=t/m,x=1,y=0;
    auto rhs=[](double v){return v*(logterm(v)-1.1);};
    for(int j=0;j<m;j++){
        double a=rhs(x),b=rhs(x+.5*d*y),c=rhs(x+.5*d*y+.25*d*d*a),e=rhs(x+d*y+.5*d*d*b);
        x+=d*(y+d*(a+b+c)/6);
        y+=d*(a+2*b+2*c+e)/6;
    }
    return x;
}
void step(const Vec& x,const Vec& p,Vec& y){
    for(int i=0;i<N;i++){
        double v=x[i];
        double L=.25*(x[wrap(i+1)]+x[wrap(i-1)]-2*v)+(x[wrap(i+5)]+x[wrap(i-5)]-2*v)/(H*H);
        y[i]=2*v-p[i]+dt*dt*(L+(logterm(v)-1)*v);
    }
}
double tap(const Vec &x,double z){
    int j=floor(z/h);
    double q=z/h-j;
    return (1-q)*x[wrap(j)]+q*x[wrap(j+1)];
}
struct Clock{
    Vec init,prev,centers,ref;
    Clock(double v){
        Vec a(N),p(N),b(N);
        double g=1/sqrt(1-v*v/C2);
        vector<complex<double>> phases(N);
        for(int i=0;i<N;i++){
            double z=h*remainder(double(i),N);
            auto shape=[&](double t){return exp(-.05*pow(g*(z-v*t),2)/C2)*osc(g*(t-v*z/C2));};
            a[i]=shape(0);p[i]=shape(-dt);
            phases[i]=polar(1.,2*pi*i/N);
        }
        Vec zeros;
        double old=0;
        for(int n=-200;n<=T+100;n++){
            if(!n){init=a;prev=p;}
            step(a,p,b);
            complex<double> pos=0;
            for(int i=0;i<N;i++){
                double v=a[i],diff=(b[i]-p[i])/(2*dt);
                double E=diff*diff+v*v*(1.1-logterm(v));
                for(int j:{1,5}){
                    double l=a[wrap(i-j)]-v,r=a[wrap(i+j)]-v;
                    E+=.5*(j==1?.25:1/(H*H))*(l*l+r*r);
                }
                pos+=E*phases[i];
            }
            double center=arg(pos)*N*h/(2*pi);
            double val=tap(a,center);
            if(n>-200&&old<0&&val>=0)zeros.push_back(n-val/(val-old));
            old=val;
            if(n>=0&&n<=T){
                centers.push_back(center);ref.push_back(val);
            }
            p.swap(a);a.swap(b);
        }
        auto age=[&](int t){
            int i=upper_bound(zeros.begin(),zeros.end(),t)-zeros.begin();
            assert(i&&i<int(zeros.size()));
            return i+(t-zeros[i-1])/(zeros[i]-zeros[i-1]);
        };
        cout<<"B "<<v<<" "<<*(upper_bound(zeros.begin(),zeros.end(),0.)-1);
        for(auto x:ref)cout<<" "<<x;
        cout<<"\n";
        cout<<"C "<<v<<" "<<centers.front()<<" "<<centers.back();
        for(int i=0;i<=T;i++)cout<<" "<<age(i)-age(0);
        cout<<"\n";
    }
};
int main(){
    cout<<setprecision(16);
    array<Vec,5> drive;
    for(auto &f:drive)f.resize(T+1);
    for(int i=0;i<8;i++)drive[0][i]=drive[2][i+20]=sin(pi*(i+.5)/8);
    drive[1][0]=1;
    for(int i=0;i<24;i++)drive[3][i]=sin(pi*(i+.5)/24)*cos(.15*i+.04*i*i);
    mt19937 rng(5923);
    for(int i=0;i<30;i++)drive[4][i]=2.*rng()/rng.max()-1;
    for(double v:{0.,.35,-.35}){
        Clock cl(v);
        for(int absent:{0,1})for(int dist:{8,20,11,14,17,-11,-14,-17}){
            bool anchor=dist==8||dist==20;
            Vec profile(N);
            for(int j=0;j<N;j++){
                double x=remainder(h*j-cl.centers.front()-dist,N*h);
                if(abs(x)<=1)profile[j]=exp(-.5*pow(x/.35,2));
            }
            for(double gain:{.01,.03,.05})if((gain==.03)==anchor)
              for(int kind=0;kind<(anchor?1:5);kind++){
                Vec x=absent?Vec(N):cl.init,p=absent?Vec(N):cl.prev,y(N);
                cout<<"S "<<v<<" "<<absent<<" "<<dist<<" "<<gain<<" "<<kind;
                for(int n=0;n<=T;n++){
                    double r=tap(x,cl.centers[n])-(absent?0.:cl.ref[n]);
                    cout<<" "<<r;
                    if(n==T)break;
                    step(x,p,y);
                    if(drive[kind][n])for(int i=0;i<N;i++)y[i]+=dt*dt*gain*profile[i]*drive[kind][n];
                    p.swap(x);x.swap(y);
                }
                cout<<"\n";
            }
        }
    }
}
