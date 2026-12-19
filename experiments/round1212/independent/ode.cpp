#include <array>
#include <vector>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <cassert>
#include <algorithm>
#include <random>
using namespace std;
constexpr int K=5;
constexpr double c2=.95,diag=1./128,Q=.3535533905932737622,PI=3.141592653589793;
struct Field{double u,p,y,b;};
using Row=array<Field,K>;
using Grid=vector<Row>;
int n,type;
double h,omega;
vector<double> shape;
inline double pos(int i){return h*i-384;}
inline double pulse(double t) {return t>=128?0:pow(sin(t*PI/128),2);}
inline double mod(int i,double a){double l=a*shape[i];return type==2?(1-.5*l)*(1-.5*l):1-l;}
inline double grad(const Row& a,const Row& b,int j){return (b[j].u-a[j].u)/h;}
inline double du2(double u,double v){return (u-v)*(2+u+v);}
void force(const Grid& s,Grid& out,double t){
 const double a=pulse(t);
 for(int i=0;i<n;i++){
  const Row &x=s[i],&r=s[i+1==n?0:i+1],&l=s[i?i-1:n-1];
  double q=mod(i,a)/16.;
  for(int j=0;j<5;j++){
   int next=(j+1)%5,pr=(j+4)%5;
   const auto& f=x[j];
   double g=grad(x,r,j),gm=grad(l,x,j);
   double right=g*(c2+Q*(x[pr].y-f.y)),left=gm*(c2+Q*(l[pr].y-l[j].y));
   double local=(1+f.u)*(du2(f.u,x[next].u)+du2(f.u,x[pr].u));
   double yprime=Q/h*(grad(x,r,next)*(r[next].p-x[next].p)-g*(r[j].p-f.p));
   out[i][j]={f.p,(right-left)/h-q*local,omega*f.b+yprime,-omega*f.y};
  }
 }
}
void increment(Grid& z,const Grid& x,const Grid& y,double t){
 for(int i=0;i<n;i++)for(int j=0;j<K;j++) {
  auto &a=x[i][j],&b=y[i][j];z[i][j]={a.u+t*b.u,a.p+t*b.p,a.y+t*b.y,a.b+t*b.b};
 }
}
double workrate(const Grid& s,double t){
 if(t>=128||!type)return 0;
 double d=0,a=pulse(t);
 for(int i=0;i<n;i++){
  double u=0;for(int j=0;j<5;j++){double f=du2(s[i][j].u,s[i][(j+1)%5].u);u+=f*f;}
  d+=shape[i]*u*(type==2?1-.5*shape[i]*a:1);
 }
 return -d*(PI/128)*sin(2*t*PI/128)*h/(5*64);
}
double measure(const Grid& s,double t,double work,bool show){
 vector<double> e(n);
 double a=pulse(t),E=0,M=0;
 for(int i=0;i<n;i++) {
  int l=i+1==n?0:i+1;
  double onsite=0,bond=0;
  for(int j=0;j<5;j++){
   auto f=s[i][j];
   double g=grad(s[i],s[l],j);
   double delta=du2(f.u,s[i][(j+1)%5].u);
   onsite+=.5*f.p*f.p+mod(i,a)*delta*delta/64;
   bond+=.5*(c2*g*g+f.y*f.y+f.b*f.b);
  }
  E+=onsite+bond;
  M+=onsite*pos(i)+bond*(pos(i)+pos(l))*.5;
  e[i]+=onsite+bond*.5;e[l]+=bond*.5;
 }
 if(!show)return E;
 double mid=M/E,A=0;
 for(int i=0;i<n;i++)if(abs(pos(i)-mid)<24)A+=e[i];
 printf("%.12g %.17g %.17g %.17g %.17g",t,E*h/5,work,mid,A/E);
 // Barycentric interpolation with binomial weights at 8 equally spaced sites.
 int first=floor(mid/h)-3+n/2;
 double w[8]={1,-7,21,-35,35,-21,7,-1};
 double z=0;
 for(int l=0;l<8;l++){
  double r=mid-pos(first+l);
  if(abs(r)<1.e-12){fill(w,w+8,0);z=w[l]=1;break;}
  w[l]/=r;z+=w[l];
 }
 for(int k:{1,2}){
  double re=0,im=0;
  for(int j=0;j<5;j++){
   double f=0;for(int l=0;l<8;l++)f+=w[l]*s[first+l][j].u;
   re+=f*cos(j*2*PI*k/5);im-=f*sin(j*2*PI*k/5);
  }
  printf(" %.17g %.17g",re/(5*z),im/(5*z));
 }
 puts("");
 return E;
}
double lift(const Grid &s,int i,int j){
 auto &x=s[i], &r=s[(i+1)%n];
 double g=grad(x,r,j),f=grad(x,r,(j+1)%5);
 return Q*.5*(f*f-g*g);
}
void check(){
 Grid x(n),v(n),f(n),trial(n);
 mt19937 rng(1212);
 uniform_real_distribution<double> gen(-.1,.1);
 for(auto &row:x) for(auto &s:row)s={gen(rng),gen(rng),gen(rng),gen(rng)};
 for(auto &row:v) for(auto &s:row)s={gen(rng),0,gen(rng),0};
 double time=63.75;
 force(x,f,time);
 double predicted=0;
 for(int i=0;i<n;i++)for(int j=0;j<5;j++)predicted-=f[i][j].p*v[i][j].u+f[i][j].b/omega*v[i][j].y;
 auto disp=[&](double eps){
  increment(trial,x,v,eps);
  for(int i=0;i<n;i++)for(int j=0;j<5;j++)trial[i][j].y+=lift(trial,i,j)-lift(x,i,j);
  return measure(trial,time,0,false);
 };
 double eps=.001;
 double numerical=(8*(disp(eps)-disp(-eps))-(disp(2*eps)-disp(-2*eps)))/(12*eps);
 fprintf(stderr,"force check h %.5g drive %d pred %.12g energy derivative %.12g abs %.4g\n",h,type,predicted,numerical,abs(predicted-numerical));
 assert(abs(predicted-numerical)<1e-6);
}
int main(int argc,char**argv){
 h=atof(argv[1]);int div=atoi(argv[2]);type=atoi(argv[3]);double amp=atof(argv[4]),sign=atof(argv[5]);
 n=round(768/h);omega=.8/h;shape.resize(n);
 Grid state(n),temp(n),k(n),sum(n);
 double dt=h/div,work=0;
 for(int i=0;i<n;i++){
  double x=pos(i),r=clamp((288-abs(x))/48.,0.,1.);
  shape[i]=type?x*diag*exp(-.5*pow(x/96.,2))*r*r*r*(10+r*(6*r-15)):0;
  for(int j=0;j<5;j++)for(int k=1;k<=2;k++){
   double u=amp*(k==1?1.:sign)*.009208151015845567*exp(-.5*pow(x/12.,2));
   state[i][j].u+=u*cos(2*PI*j*k/5);
   state[i][j].p+=u*sin(PI*k/5)/sqrt(2.)*sin(2*PI*j*k/5);
  }
 }
 check();
 for(int step=0;step<=round(216/dt);step++){
  double t=step*dt;
  if(step%int(round(.25/dt))==0)measure(state,t,work,true);
  if(t>=216)break;
  for(int r=0;r<4;r++){
   double tr=t+dt*(r==0?0.:r==3?1.:.5);
   auto &y=r==0?state:temp;
   force(y,k,tr);
   double factor=(r==0||r==3)?1:2;
   work+=dt*factor/6*workrate(y,tr);
   if(!r)sum=k;else increment(sum,sum,k,factor);
   if(r<3)increment(temp,state,k,(r==2?dt:.5*dt));
  }
  increment(state,state,sum,dt/6);
 }
}
