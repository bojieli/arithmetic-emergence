#include <cmath>
#include <fstream>
#include <vector>
#include <iostream>
#include <cstdlib>
#include <algorithm>
#include <omp.h>
using namespace std;
struct Point{double x,y,z,w,a,re[5],im[5];};
struct Result{double x,y,z,k,F,A,R;};
double C(double x,double t,double h){return x==0?1:cos(x*t)*sin(x*h)/(x*h);}
double response(double k,double s,double ck,double t,double h){
 double d=k*k-s*s;
 if(k==0&&s==0)return t*t/2+h*h/6;
 if(abs(d)<1e-9){
  double y=.5*(k+abs(s));
  if(y*(t+h)<.001)return t*t/2+h*h/6;
  return (t*sin(y*t)*sin(y*h)/(y*h)-cos(y*t)*(cos(y*h)-sin(y*h)/(y*h))/y)/(2*y);
 }
 double x=(s-k)/2,z=(s+k)/2;
 if(max(abs(k),abs(s))*(t+h)<.02)return (t*t+h*h/3)/2-(k*k+s*s)*(pow(t,4)+2*t*t*h*h+pow(h,4)/5)/24;
 return (C(s,t,h)-ck)/d;
}
double sym(double p){return 2.08-2*(.12*cos(4*p)+.96*cos(p)-.08*cos(6*p)+.04*cos(5*p));}
int main(int argc,char**argv){
 double L=atof(argv[1]),S=atof(argv[2]),cut=atof(argv[3]),t=S*atof(argv[4]),h=S*.5;
 int n=floor(cut*L/(2*M_PI*S)),l=2*n+1,bound=floor(2*cut*L/(2*M_PI*S));
 auto id=[&](int x,int y,int z){return ((x+n)*l+y+n)*l+z+n;};
 vector<int>index(l*l*l,-1);
 ifstream in(argv[5],ios::binary);Point p;vector<Point>P;
 while(in.read((char*)&p,sizeof(Point))){index[id(p.x,p.y,p.z)]=P.size();P.push_back(p);}
 vector<Result> A;
 for(int x=0;x<=bound;x++)for(int y=-bound;y<=bound;y++)for(int z=-bound;z<=bound;z++){
 if(x==0&&(y<0||(y==0&&z<0)))continue;
 if(x*x+y*y+z*z>pow(2*cut*L/(2*M_PI*S),2))continue;
 double f=2*M_PI/L;double K=sqrt(max(0.,sym(f*x)+sym(f*y)+sym(f*z)));
 if(x==0&&y==0&&z==0)K=0;
 A.push_back({double(x),double(y),double(z),K,0,0,0});}
 #pragma omp parallel for schedule(dynamic,24)
 for(int i=0;i<(int)A.size();i++){
 auto &a=A[i];int x=a.x,y=a.y,z=a.z;double ck=C(a.k,t,h),total=0,stat=0,sum=0;
 for(int u=max(-n,x-n);u<=min(n,x+n);u++)for(int v=max(-n,y-n);v<=min(n,y+n);v++){
 int i0=id(u,v,0),i1=id(u-x,v-y,-z);
 for(int w=max(-n,z-n);w<=min(n,z+n);w++){
 int j=index[i0+w],k=index[i1+w];if(j<0||k<0)continue;
 auto &r=P[j];auto &s=P[k];
 double c=0;for(int l=0;l<5;l++)c+=r.re[l]*s.re[l]+r.im[l]*s.im[l];
 c*=r.a*s.a;
 double U=r.w/s.w+s.w/r.w;
 double minus=(1-U)*response(a.k,r.w-s.w,ck,t,h),plus=(1+U)*response(a.k,r.w+s.w,ck,t,h);
 total+=c*(minus+plus);sum+=c*plus;stat+=c;
 }}
 a.F=total;a.A=stat;a.R=sum;
 }
 ofstream out(argv[6],ios::binary);out.write((char*)A.data(),A.size()*sizeof(Result));cerr<<P.size()<<" "<<A.size()<<endl;
}
