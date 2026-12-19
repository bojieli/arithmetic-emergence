#include <complex>
using C=complex<double>;
using Read=array<C,2>;
constexpr double dtRead=.25;
struct Path {
 double x=0,p=0,sm=0;
 vector<double> speed,xs;
 vector<Read> history;
 double margin=1.e3;
 int clips=0;
};
array<Path,5> paths;
Read readq(const Grid& state,double x) {
 const int base=floor(x/h)-3+n/2;
 double w[8]={1,-7,21,-35,35,-21,7,-1},z=0;
 for(int l=0;l<8;l++){
   double r=x-pos(base+l);
   if(abs(r)<1.e-11){fill(w,w+8,0);z=w[l]=1;break;}
   w[l]/=r;z+=w[l];
 }
 Read out{};
 for(int j=0;j<5;j++){
   double u=0;for(int l=0;l<8;l++)u+=w[l]*state[base+l][j].u;
   for(int k=1;k<=2;k++)out[k-1]+=u/(5*z)*polar(1.,-2*PI*k*j/5);
 }
 return out;
}
void potential(Path& path,double t,double factor) {
 // The reachable path |x| < 160 always lies inside the taper.
 auto rhs=[&](C state,double time){
  double x=state.real(),p=state.imag();assert(abs(x)<240);
  double r=x/96, w=type?diag*pulse(time)*exp(-.5*r*r):0;
  double g=x*w, dg=w*(1-r*r);
  double a=type==2?pow(1-.5*g,2):1-g;
  double da=type==2?-(1-.5*g)*dg:-dg;
  double H=sqrt(a+c2*p*p);
  return C(c2*p/H,-.5*da*factor/H);
 };
 C u(path.x,path.p);
 double d=dtRead;
 C v=rhs(u,t),w=rhs(u+.5*d*v,t+.5*d),m=rhs(u+.5*d*w,t+.5*d),f=rhs(u+d*m,t+d);
 u+=(v+2.*w+2.*m+f)*d/6.;
 path.x=u.real();path.p=u.imag();
}
void local(const Grid& state,double time){
 static Grid last,prev;
 int k=lround(time/dtRead);
 for(int mode=0;mode<5;mode++){
  Path& path=paths[mode];
  double x=path.x;
  path.xs.push_back(x);
  Read val=readq(state,x);
  printf(" %.16g",x);
  for(auto a:val)printf(" %.16g %.16g",real(a),imag(a));
  if(mode<=1)potential(path,time,mode==0?1.:.9);
  if(mode==2||mode==3){
   double raw=0;
   if(k>=2){
     double mid=path.xs[k-1];
     Read a=readq(last,mid-.5),b=readq(last,mid+.5),c=readq(prev,mid),d=readq(state,mid);
     for(int j=0;j<2;j++){
       double wave=arg(b[j]*conj(a[j])),freq=arg(c[j]*conj(d[j]))/.5;
       raw+=.5*c2*wave/freq;
     }
   }
   path.speed.push_back(raw);
   if(k>=18){
     double used=path.speed[k-16];
     double reach=abs(path.xs[k-17]-x)+.5+4*h;
     path.margin=min(path.margin,4*sqrt(c2)-reach);
     double old=path.sm;
     path.sm+=(1-exp(-dtRead/6))*(clamp(used,-.5,.5)-old);
     double drive=path.sm+(mode==2?10.25:0)*(path.sm-old)/dtRead;
     if(abs(used)>.5||abs(drive)>.5)path.clips++;
     path.x+=clamp(drive,-.5,.5)*dtRead;
   }
  }
  if(time==368)fprintf(stderr,"path %d end %.8g margin %.8g clips %d\n",mode,x,path.margin,path.clips);
 }
 prev.swap(last);last=state;
}
