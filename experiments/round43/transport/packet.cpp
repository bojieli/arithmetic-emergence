#include <vector>
#include <array>
#include <iostream>
#include <cmath>
#include <iomanip>
#include <algorithm>
using namespace std;
const double pi=acos(-1.),dt=.2,v=.4;
double force(double x){return x==0?0:x*(.1*log(x*x)-1.3);}
using V=vector<double>;
pair<double,double> osc(double t){
    int n=ceil(abs(t)*256)+1;
    double h=t/n,a=1,b=0;
    for(int i=0;i<n;i++){
        double k=force(a),l=force(a+h*b/2),m=force(a+h*(b+h*k/2)/2),p=force(a+h*(b+h*l/2));
        a+=h*(b+h*(k+l+m)/6);
        b+=h*(k+2*l+2*m+p)/6;
    }return {a,b};
}
double wrap(double x,int n){return remainder(x,double(n));}
double sq(double x){return x*x;}
double onsite(double x){return x==0?0:.1*log(x*x);}
void solve(int m,int d,int axis,double eps,int twist,double E,int steps,bool direct){
    int n=d<3?1:m,R=d==4&&direct?m:1;
    int N=m*m*n*R*5;
    auto id=[&](int x,int y,int w,int r,int z){return ((((x+m)%m*m+(y+m)%m)*n+(w+n)%n)*R+(r+R)%R)*5+(z+5*m)%5;};
    vector<array<int,8>> G(N);
    V u(N),old(N),f(N);
    double g=1/sqrt(1-v*v);
    V p0(m),p1(m),cs(m),sn(m),h(m);
    for(int i=0;i<m;i++){
        double a=wrap(i,m);
        auto [y,b]=osc(-g*v*a);
        p0[i]=y;
        p1[i]=g*b+.1*g*g*v*a*y;
        cs[i]=cos(2*pi*i/m);sn[i]=sin(2*pi*i/m);
        h[i]=exp(-.05*a*a);
    }
    double shift=0,res=0;
    if(d==4){
        V w=h;
        for(int t=0;t<1000;t++){
            double s=0;
            for(int i=0;i<m;i++){
                w[i]=h[i]-.2*((2-onsite(h[i]))*h[i]-h[(i+1)%m]-h[(i+m-1)%m]);
                s+=w[i]*w[i];
            }
            for(int i=0;i<m;i++)h[i]=w[i]/sqrt(s);
        }
        double J=0;
        for(int i=0;i<m;i++)J+=sq(h[i]-h[(i+1)%m])-onsite(h[i])*sq(h[i]);
        for(int i=0;i<m;i++)res=max(res,abs((2-onsite(h[i])-J)*h[i]-h[(i+1)%m]-h[(i+m-1)%m]));
        if(!direct)shift=J;
        if(E<0)E=-E*exp(10*J);
    }
    for(int x=0;x<m;x++)for(int y=0;y<m;y++)for(int w=0;w<n;w++)for(int r=0;r<R;r++)for(int z=0;z<5;z++){
        int i=id(x,y,w,r,z),j=twist?x:0;
        G[i]={id(x+1,y,w,r,z),id(x-1,y,w,r,z),id(x,y+1,w,r,z+j),id(x,y-1,w,r,z-j),id(x,y,w+1,r,z),id(x,y,w-1,r,z),id(x,y,w,r+1,z),id(x,y,w,r-1,z)};
        int a=axis==0?x:w;
        double envelope=(1+eps*((z==0?5.:0.)-1))*exp(-.05*(sq(wrap(x,m))+sq(wrap(y,m))+sq(wrap(w,n))+(g*g-1)*sq(wrap(a,m))))*(R==1?1:h[r]);
        u[i]=envelope*p0[a];old[i]=envelope*p1[a];
    }
    int deg=2*(R>1?4:min(d,3));
    auto acceleration=[&](int i){
        double s=0; for(int q=0;q<deg;q++)s+=u[G[i][q]];
        return s-(deg+1+shift-onsite(u[i]))*u[i];
    };
    double Ec=0,S=0;
    for(int i=0;i<N;i++){
        Ec+=.5*(sq(old[i])-u[i]*acceleration(i)+.1*sq(u[i]));S+=sq(u[i]);
    }
    double lo=0,hi=8;
    for(int i=0;i<80;i++){
        double s=(lo+hi)/2;
        if(s*s*(Ec-.1*log(s)*S)<E)lo=s;else hi=s;
    }
    for(int i=0;i<N;i++)u[i]*=lo;
    for(int i=0;i<N;i++)old[i]=u[i]-dt*lo*old[i]+.5*dt*dt*acceleration(i);
    for(int t=0;t<=steps;t++){
        for(int i=0;i<N;i++)f[i]=2*u[i]-old[i]+.04*acceleration(i);
        if(t%10==0){
            double dst1=0,dst2=0;
            double c=0,s=0,cc=0,ss=0,all=0,hidden=0,core=0,ax=0,tag=0,en=0;
            for(int i=0;i<N;i+=5){
                int x=i/(5*m*n*R),y=i/(5*n*R)%m,w=i/(5*R)%n,r=i/5%R;
                int j=axis==0?x:w;
                double P=0,Q=0,M=0;
                for(int z=i;z<i+5;z++){
                    double a=u[z],p=(f[z]-old[z])/.4;
                    en+=.5*(p*p-a*acceleration(z)+.1*a*a);
                    P+=p;Q+=a;M+=p*p+a*a;
                }
                double H=max(0.,M-(P*P+Q*Q)/5);
                all+=M;hidden+=H;c+=cs[j]*M;s+=sn[j]*M;cc+=cs[j]*H;ss+=sn[j]*H;
                if(abs(wrap(j-v*t*dt,m))<=3.00000001){ax+=M;tag+=H;
                    for(int z=0;z<5;z++){
                        int a=i+z,b=i+(z+1)%5,k=i+(z+2)%5;
                        dst1+=sq(u[a]-u[b])+sq((f[a]-old[a]-f[b]+old[b])/.4);
                        dst2+=sq(u[a]-u[k])+sq((f[a]-old[a]-f[k]+old[k])/.4);
                    }}
                double tr=sq(wrap(x,m))+sq(wrap(y,m))+sq(wrap(w,n))+sq(wrap(r,R))-sq(wrap(j,m))+sq(wrap(j-v*t*dt,m));
                if(d==4&&!direct){for(int l=0;l<m;l++)if(tr+sq(wrap(l,m))<=25.00000001)core+=M*sq(h[l]);}
                else if(tr<=25.00000001)core+=M;
            }
            cout<<m<<" "<<d<<" "<<axis<<" "<<eps<<" "<<twist<<" "<<E<<" "<<direct<<" "<<res<<" "<<t<<" "<<lo<<" "<<en<<" "<<core/all<<" "<<ax/all<<" "<<hidden/all<<" "<<(eps?tag/hidden:0)<<" "<<hypot(c,s)/all<<" "<<m*atan2(s,c)/(2*pi)<<" "<<(eps?hypot(cc,ss)/hidden:0)<<" "<<(eps?m*atan2(ss,cc)/(2*pi):0)<<" "<<sqrt(min(dst1,dst2)/E)<<" "<<shift<<"\n";
        }
        old.swap(u);u.swap(f);
    }
}
int main(){
    cout<<setprecision(16);
    for(int d:{2,3,4})for(int axis:{0,2})if(d>2||!axis){
      for(int twist:{0,1})for(double eps:{0.,.08,1.})solve(30,d,axis,eps,twist,100,150,false);
      for(double eps:{0.,.08,1.})solve(40,d,axis,eps,1,100,150,false);
      for(double eps:{0.,1.})solve(30,d,axis,eps,1,25,150,false);
    }
    for(int axis:{0,2})solve(30,4,axis,.08,1,-100,150,false);
    for(int dir:{0,1})solve(20,4,0,1.,1,100,30,dir);
}
