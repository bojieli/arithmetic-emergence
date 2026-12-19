#include <complex>
#include <algorithm>
#include <array>
using Z=complex<double>;
constexpr double pi=3.141592653589793,scale=4*pi/125,dt0=.05;
constexpr int stride=2,Batch=250,Mode=3,Width=5,Modes=Mode*Width;
struct Shell {
 double v[125],g[125],u[125];
};
double mass[Mode];
Z basis[Modes][125];
struct Frame{
 Z v[Modes],g[Modes];
 double total,u;
};
Frame project(const Shell &s){
 Frame p={};
 for(int c=0;c<125;c++){
   p.total-=scale*s.v[c]*s.g[c];
   p.u+=s.u[c]/125;
 }
 for(int j=0;j<Modes;j++)for(int c=0;c<125;c++){
   p.v[j]+=s.v[c]*basis[j][c];p.g[j]+=s.g[c]*basis[j][c];
 }
 return p;
}
// Positive exponent for exp(-ift) field.
void fft(vector<Z> &a){
 int n=a.size();
 for(int i=1,j=0;i<n;i++){
   int bit=n>>1;while(j&bit){j^=bit;bit>>=1;}j^=bit;
   if(i<j)swap(a[i],a[j]);
 }
 for(int len=2;len<=n;len*=2){
   Z d=polar(1.,2*pi/len);
   for(int i=0;i<n;i+=len){
     Z z=1.;
     for(int j=0;j<len/2;j++){
        Z a0=a[i+j],b=z*a[i+j+len/2];
        a[i+j]=a0+b;a[i+j+len/2]=a0-b;
        z*=d;
     }
   }
 }
}
void analyze(const vector<Frame>& buf,int end,int radius,int taper){
 int n=buf.size(),N=1;while(N<n)N*=2;
 vector<double> w(n,1.);
 double weight=0,all=0,mean=0;
 for(int i=0;i<n;i++){
   if(taper)w[i]=.5-.5*cos(2*pi*i/(n-1));
   double a=w[i]*w[i];weight+=a;all+=a*buf[i].total;mean+=a*buf[i].u;
 }
 for(int z=0;z<Mode;z++){
   vector<double> P(N);
   vector<Z> v(N),g(N);
   double direct=0;
   for(int j=Width*z;j<Width*(z+1);j++){
     for(int i=0;i<n;i++){
       v[i]=buf[i].v[j]*w[i];g[i]=buf[i].g[j]*w[i];
       direct-=2*scale*real(conj(v[i])*g[i])/weight;
     }
     fill(v.begin()+n,v.end(),Z{});fill(g.begin()+n,g.end(),Z{});
     fft(v);fft(g);
     for(int i=0;i<N;i++)P[i]-=2*scale*real(conj(v[i])*g[i])/(weight*N);
   }
   double edge=2*asin(mass[z]*dt0/2)/dt0;
   double total=0,above=0,below=0,other=0,peak=-1.e100,fpeak=0;
   for(int i=0;i<N;i++){
     double f=2*pi*(i<N/2?i:i-N)/(stride*N);
     total+=P[i];
     bool band=z==0?fabs(f+.817)<.016:z==1?fabs(f-.412)<.02:fabs(fabs(f)-.407)<.02;
     if(!band){other+=P[i];continue;}
     if(fabs(f)>edge){
       above+=P[i];
       if(P[i]>peak){peak=P[i];fpeak=f;}
     }else below+=P[i];
   }
   if(!isfinite(total)||fabs(total-direct)>1e-14*(1+fabs(total)))exit(9);
   printf("F %d %d %d %d %d %.12g %.12g %.12g %.12g %.12g %.12g %.12g %.12g\n",
          end-stride*n,end,radius,taper,z,mean/weight,all/weight,total,above,below,other,fpeak,peak);
 }
 fflush(stdout);
}
