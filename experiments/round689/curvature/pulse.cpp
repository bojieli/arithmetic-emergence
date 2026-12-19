#include <algorithm>
#include <vector>
#include <cmath>
#include <cstdio>
#include <cstdlib>
using namespace std;
constexpr int C=25,H=16*C;
constexpr double pi=3.141592653589793,om=.4156269377774533;
int N,m,A,B;
double h,dt;
int neigh[4][C];
void force(double *x,double *s,double *a){
 for(int i=0;i<m;i++)s[i]=x[i]*x[i]-1;
 for(int i=0;i<H;i++){
  s[i-H]=s[m+i-H];s[m+i]=s[i];x[i-H]=x[m+i-H];x[m+i]=x[i];
 }
 for(int j=0;j<m;j+=C)for(int k=0;k<C;k++){
  int i=j+k;
  double M=.75*s[i]-.125*(s[j+neigh[0][k]]+s[j+neigh[1][k]]+s[j+neigh[2][k]]+s[j+neigh[3][k]]);
  a[i]=M;
 }
 for(int i=0;i<m;i++){
 #define Q(r) (s[i+C*(r)]+s[i-C*(r)])
 double M=a[i]-(73920*Q(1)+13860*Q(4)-9240*Q(6)-2464*Q(9)+2016*Q(11)+264*Q(14)-231*Q(16))/625000;
 double G=(16*((x[i]-x[i-5*C])+(x[i]-x[i+5*C]))-((x[i]-x[i-10*C])+(x[i]-x[i+10*C])))/(300*h*h);
 a[i]=-.5*x[i]*M-G;
 }
}
double dx(int n,int b){return h*((n-b+N+N/2)%N-N/2);}
void emit(double *x,double *v,int b,double amp,double W,int dir){
 for(int n=0;n<N;n++){
 double d=dx(n,b);if(abs(d)>=W)continue;
 double u=d*pi/(2*W), f=amp*pow(cos(u),8), p=dir*4*pi/W*tan(u)*f;
 for(int k=0;k<C;k++){x[n*C+k]+=f;v[n*C+k]+=p;}
 }
}
int main(int argc,char**argv){
 double D=atof(argv[1]); h=atof(argv[2]);dt=atof(argv[3]);
 double L=atof(argv[4]),T=atof(argv[5]),W=atof(argv[6]),amp=atof(argv[7]),sig=atof(argv[8]);
 int replies=atoi(argv[9]);double eps=atof(argv[10]);
 N=lround(L/h);m=N*C;A=N/2;B=A+lround(D/h);
 vector<double>X(m+2*H),S(m+2*H),V(m),F(m);
 auto x=X.data()+H,s=S.data()+H,v=V.data(),a=F.data();
 bool mixed=argc>11&&atoi(argv[11]);
 double re[2][C],im[2][C];
 for(int k=0;k<C;k++){
 int i=k/5,z=k%5;
 neigh[0][k]=5*((i+1)%5)+z;neigh[1][k]=5*((i+4)%5)+z;
 neigh[2][k]=5*i+(z+i)%5;neigh[3][k]=5*i+(z-i+5)%5;
 
 for(int n=0;n<N;n++){
 int j=n*C+k;x[j]=1;
 for(int b:{A,B}){
 bool other=(b==B&&mixed);
 double w=i==0?1.:(other?((i==1||i==4)?.4832239945716855:.13480999417820874):.30901699437494745);
 double u=(other?2:4)*pi*z/5;
 re[b==B][k]=w*cos(u);im[b==B][k]=-w*sin(u);
 double t=u+(b==A?0.:atof(argv[13])),e=eps*w*(sig>0?exp(-.5*pow(dx(n,b)/sig,2)):(b==A?1.:0.));
 x[j]+=e*cos(t);v[j]-=e*(other?.3594356706798569:om)*sin(t);
 }
 }
 }
 if(argc<=12||!atoi(argv[12]))emit(x,v,A,amp,20,1);
 force(x,s,a);
 double old[2]={},last[2]={};
 bool point=argc>12&&atoi(argv[12]);
 double ph[2]={},lastangle[2]={},trigger[2]={0,1.e9},shape[2]={};
 int pending=1,count=0;
 for(int t=0;t<=lround(T/dt);t++){
 double Y[2]={},phases[2];
 for(int r:{0,1,-1,4,-4,5,-5,6,-6,9,-9,10,-10,11,-11,14,-14,16,-16})
   fwrite(x+(A+r)*C,sizeof(double),C,stdout);
 for(int l=0;l<2;l++){
 int b=(l?B:A);double rr=0,ii=0;
 for(int k=0;k<C;k++){double z=x[b*C+k]-1;Y[l]+=z/C;rr+=re[l][k]*z;ii+=im[l][k]*z;}
 double ang=atan2(ii,rr);
 if(t)ph[l]+=remainder(ang-lastangle[l],2*pi)/(2*pi);
 lastangle[l]=ang;
 phases[l]=ang;
 }
 int event=0;
 if(pending>=0&&t>=2){
 int l=pending,sgn=l==1?1:-1;
 if(last[l]*sgn>.0004&&(last[l]-old[l])*sgn>0&&(last[l]-Y[l])*sgn>=0){
 event=sgn;
 if(l==1)count++;
 if((l==1&&count<=replies)||(l==0&&count<replies)){
 if(point) trigger[l]=ph[l];
 else emit(x,v,l?B:A,l?-amp:amp,l?W:20,l?-1:1);
 force(x,s,a);pending=1-l;
 }else pending=-1;
 }
 }
 if(point) for(int l=0;l<2;l++){
 double u=(ph[l]-trigger[l])/2.6;
 double val=u>0&&u<1?pow(sin(pi*u),8):0.;
 int b=atoi(argv[12])==5?2:0;
 for(int k=-b*C;k<(b+1)*C;k++)v[C*(l?B:A)+k]+=(l?-1.:1.)*(2*amp/h)/(2*b+1)*(val-shape[l]);
 shape[l]=val;
 }
 double tag[5]={Y[0],Y[1],phases[0],phases[1],double(event)};fwrite(tag,sizeof(double),5,stdout);
 for(int l=0;l<2;l++){old[l]=last[l];last[l]=Y[l];}
 for(int i=0;i<m;i++){v[i]+=.5*dt*a[i];x[i]+=dt*v[i];}
 force(x,s,a);
 for(int i=0;i<m;i++)v[i]+=.5*dt*a[i];
 }
}
