#include <array>
#include <vector>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <algorithm>
using namespace std;
constexpr double B=.95/4;double m[]={.4156269377774534,.4156269377774534,.3594356706798569,.3594356706798569};
struct Cell {double R=0,Hy=0,F=0,z[4]{},p[4]{},y=0,v=0,H=1;};
int main(int argc,char**argv){
 if(argc!=7)return 1;
 double alpha=atof(argv[6]);auto K=[&](const Cell& c){return 1+alpha*(c.H-1);};
 double L=atof(argv[4])*sqrt(B)/m[2],A=L*L;double s=atof(argv[1]),h=atof(argv[2]),dt=atof(argv[3]);
 if(s==1.5){
  FILE *spec=fopen("../../round1812/species/spectrum.txt","r");if(!spec)return 9;
  for(int k=0;k<36;k++){
   double x;if(fscanf(spec,"%lf",&x)!=1)return 10;
   if(k==24||k==25)m[k-24]=sqrt(x);
   if(k==34||k==35)m[k-32]=sqrt(x);
  }
  fclose(spec);
 }
 int N=int(ceil((sqrt(B)*1200+120)/h));vector<Cell>a(N+1);
 int end=lround(128/h);vector<array<double,5>> tab(end+1);
 char file[128];snprintf(file,sizeof(file),"../../round1818/duration/profile-%g-%g.txt",s,h);FILE* f=fopen(file,"r");if(!f)return 2;
 for(auto& row:tab)for(auto& v:row)if(fscanf(f,"%lf",&v)!=1)return 3;
 fclose(f);
 auto update=[&](Cell& c){
  double b=1/(c.y*c.y+A);c.F=c.y*c.y*b;c.H=1+c.R*c.F;c.Hy=2*c.R*c.y*A*b*b;
 };
 auto metric=[&](Cell& c){c.R=0;for(int k=0;k<4;k++)c.R+=m[k]*m[k]*c.z[k]*c.z[k]/B;update(c);};
 for(int i=1;i<=N;i++){
  double r=i*h;int k=i;auto& c=a[i];
  if(k<=end)for(int j=0;j<2;j++){
   c.z[2*j]=tab[k][1+j];c.p[2*j+1]=tab[k][1+j]*tab[k][3+j];
  }
  double ybase=k<=end?tab[k][0]:r+(tab[end][0]-128);
  double x0=(r/sqrt(B)-480)/72.,w=max(0.,1.-x0*x0);
  double D=12/sqrt(11.)*pow(10./11.,5),eps=atof(argv[5]);
  c.y=ybase+sqrt(B)*eps*72*pow(w,6)/(2*D);metric(c);
  c.v=K(c)*sqrt(B)*eps*(-12*x0*pow(w,5))/(2*D);
 }
 auto drift=[&](double d){for(int i=1;i<N;i++){auto& c=a[i];for(int k=0;k<4;k++)c.z[k]+=d*c.p[k];metric(c);}};
 auto shear=[&](double d){for(int i=1;i<N;i++){
  auto& c=a[i];
  double p=c.v;
  for(int k=0;k<4;k++)p=c.v+.25*d*alpha*c.Hy*(p/K(c))*(p/K(c));
  double y=c.y,v=p/K(c),q=v*v*c.F;
  for(int k=0;k<4;k++){c.y=y+.5*d*(v+p/K(c));update(c);}
  double u=p/K(c);
  c.v=p+.25*d*alpha*c.Hy*u*u;
  for(int k=0;k<4;k++)c.p[k]+=.5*d*alpha*m[k]*m[k]*c.z[k]*(q+u*u*c.F)/B;
 }};
 auto step=[&](double d){
  drift(d/2);shear(d/2);
  for(int i=1;i<N;i++){
   auto& c=a[i];auto& l=a[i-1];auto& r=a[i+1];
   double L=(c.y-l.y)/h,R=(r.y-c.y)/h;
   c.v-=.25*d*B*c.Hy*(R*R+L*L);c.v+=d*B*((r.H+c.H)*R-(l.H+c.H)*L)/(2*h);
   for(int k=0;k<4;k++)c.p[k]+=d*(B*(r.z[k]-2*c.z[k]+l.z[k])/(h*h)-.5*c.F*m[k]*m[k]*c.z[k]*(R*R+L*L));
  }
  shear(d/2);drift(d/2);
 };
 double E0=0,I0=0,Q0[2]={},b=1/(2-cbrt(2.));
 for(int t=0;t<=lround(1200/dt);t++){
  if(t%lround(.5/dt)==0){
   fprintf(stderr,"%.1f",t*dt);
   for(int idx:{1,int(lround(10/h))})for(double x:a[idx].z)fprintf(stderr," %.16g",x);
   int j=1;
   while(j<N && a[j].y<10)j++;
   if(j<2||j+1>=N)return 8;
   for(int k=j-2;k<=j+1;k++){
    if(k>0 && a[k].y<=a[k-1].y)return 9;
   }
   double r=0,q[4]={};
   for(int k=j-2;k<=j+1;k++){
    double w=1;
    for(int b=j-2;b<=j+1;b++)if(k!=b)w*=(10-a[b].y)/(a[k].y-a[b].y);
    r+=w*k*h;
    for(int b=0;b<4;b++)q[b]+=w*a[k].z[b];
   }
   for(double v:q)fprintf(stderr," %.16g",v);
   fprintf(stderr," %.16g\n",r);
  }
  if(t%lround(8/dt)==0){
   double E=0,I=0,J=0,Q[2]={},C[2]={};
   for(int i=0;i<N;i++){
    auto& c=a[i];auto& r=a[i+1];double g=(r.y-c.y)/h,H=(c.H+r.H)/2;
    double w=0;
    for(int k=0;k<4;k++){double z=(r.z[k]-c.z[k])/h;w+=.5*(B*z*z+c.p[k]*c.p[k]);}
    double U=w+.5*B*(1-1/H);I+=U;
    E+=U+.5*c.v*c.v/K(c)+.5*B*H*(g-1/H)*(g-1/H);
    if(i*h<24)J+=U;
    for(int j=0;j<2;j++){int k=2*j;double q=c.z[k]*c.p[k+1]-c.z[k+1]*c.p[k];Q[j]+=q;if(i*h<24)C[j]+=q;}
   }
   if(t==0){E0=E;I0=I;for(int j=0;j<2;j++)Q0[j]=Q[j];}
   printf("%.1f %.12g %.12g %.12g %.12g %.12g %.12g\n",t*dt,E/E0-1,Q[0]/Q0[0]-1,Q[1]/Q0[1]-1,J/I0,C[0]/Q0[0],C[1]/Q0[1]);
  }
  if(ferror(stdout)||ferror(stderr))return 11;
  if(t==lround(1200/dt))break;
  step(b*dt);step((1-2*b)*dt);step(b*dt);
 }
}
