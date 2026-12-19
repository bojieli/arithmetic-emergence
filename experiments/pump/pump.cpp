// clang++ -std=c++17 -O3 pump.cpp -o pump
#include <cmath>
#include <iostream>
#include <iomanip>
#include <vector>
using namespace std;
const double tau=2*acos(-1.);
struct V {double x,y,z;
 V operator+(V b)const{return {x+b.x,y+b.y,z+b.z};}
 V operator-(V b)const{return {x-b.x,y-b.y,z-b.z};}
 V operator*(double r)const{return {x*r,y*r,z*r};}
};
double dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}
V cross(V a,V b){return {a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x};}
double norm(V a){return sqrt(dot(a,a));}
V unit(V a){return a*(1./norm(a));}
struct Map {int a,b,c,d;double offset,warp;
 V H(double k,double t,V* velocity=nullptr)const{
    double x=a*k+b*t, y=c*k+d*t;
    double u=x+warp*sin(y),v=y+warp*sin(x);
    double uk=a+warp*c*cos(y),vk=c+warp*a*cos(x);
    double C=cos(u),S=sin(u),D=cos(v),E=sin(v);
    double w=.6*(D+offset),dw=-.6*E*vk;
    if(velocity)*velocity={dw*(1-C)-(1-w)*S*uk,-dw*S+(1-w)*C*uk,1.2*D*vk};
    return {1+w+(1-w)*C,(1-w)*S,1.2*E};
 }
};
double area(V x,V y,V z){return 2*atan2(dot(x,cross(y,z)),1+dot(x,y)+dot(y,z)+dot(z,x));}
double charge(Map m,int n){
 vector<V> mesh(n*n);
 for(int i=0;i<n;i++)for(int j=0;j<n;j++)mesh[i*n+j]=unit(m.H(tau*i/n,tau*j/n));
 double tot=0;
 for(int i=0;i<n;i++)for(int j=0;j<n;j++){
 int r=(i+1)%n,s=(j+1)%n;
 V x=mesh[i*n+j],y=mesh[r*n+j],z=mesh[r*n+s],w=mesh[i*n+s];
 tot+=area(x,y,z)+area(x,z,w);}
 return -tot/(2*tau);
}
void test(Map m,double T,int n,int steps,int kind=0){
 double Q=0,exc=0,dist=0,mind=1e9,err=0,dt=T/steps;
 for(int i=0;i<n;i++){
 double k=tau*i/n;
 V h0=unit(m.H(k,0)),s=h0*(kind==1?1.:kind==2?0.:-1.),s0=s;
 for(int j=0;j<steps;j++){
    double t=tau*(j+.5)/steps;V vel;
    V h=m.H(k,t,&vel);double freq=2*norm(h);mind=min(mind,freq);
    V axis=h*(2/freq),par=axis*dot(axis,s),per=s-par,w=cross(axis,s);
    double C=cos(freq*dt),S=sin(freq*dt);
    V integ=par*dt+per*(S/freq)+w*((1-C)/freq);
    Q+=dot(vel,integ);
    s=par+per*C+w*S;err=max(err,abs(norm(s)-norm(s0)));
 }
 exc+=(1+dot(s,h0))/2;
 dist+=norm(s-s0)/2;
 }
 cout<<m.a<<','<<m.b<<','<<m.c<<','<<m.d<<','<<m.offset<<','<<m.warp<<','<<T<<','<<n<<','<<steps<<','<<kind<<','<<charge(m,48)<<','<<charge(m,96)<<','<<Q/n<<','<<exc/n<<','<<dist/n<<','<<mind<<','<<err<<'\n';
}
int main(){
 cout<<setprecision(12)<<"a,b,c,d,offset,warp,T,N,steps,initial,C48,C96,Q,upper,return_distance,min_sampled_gap,norm_error\n";
 int a,b,c,d,n,l,kind;double o,w,t;
 while(cin>>a>>b>>c>>d>>o>>w>>t>>n>>l>>kind)test({a,b,c,d,o,w},t,n,l,kind);
 return 0;
}
