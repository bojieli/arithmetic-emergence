#include <cstdio>
#include <cmath>
#include <vector>
#include <cstdlib>
using namespace std;
const int B=25;
double T[5][5];
void flip(double*x,double*y){
 for(int i=0;i<B;i+=5)for(int j=0;j<5;j++){
  double s=0;for(int k=0;k<5;k++)s+=T[j][k]*x[i+k];y[i+j]=s;
 }
}
double grad(double*x,double*f){
 double b[B],e=0;
 for(int j=0;j<B;j++)b[j]=x[j]*(2+x[j]);
 for(int j=0;j<B;j++){
  int i=j/5,z=j%5;
  double g=(4*b[j]-b[(j+5)%25]-b[(j+20)%25]-b[5*i+(z+i)%5]-b[5*i+(z+5-i)%5])/8;
  e+=b[j]*g/8; f[j]=(1+x[j])*g/2;
 }
 return e;
}
int main(int argc,char**argv){
 double h=atof(argv[1]),dt=atof(argv[2]);int mode=atoi(argv[3]);
 for(int i=0;i<5;i++)for(int j=0;j<5;j++)T[i][j]=(i==j)-.8*cos(2*M_PI*(i-j)/5);
 int N=lround(1000/h),L=(N+2)*B;
 vector<double>u(L),v(L),a(L),V(N+1),q(L),p(L);double om,E;
 FILE*f=fopen(argv[4],"rb");if(!f||fread(&om,8,1,f)!=1||fread(&E,8,1,f)!=1||fread(q.data(),8,L,f)!=L||fread(p.data(),8,L,f)!=L)return 2;
 for(int i=0;i<L;i++){u[i]=q[i]*h*(i/B);v[i]=p[i]*h*(i/B);}
 vector<double> local(L);int last=lround((fabs(atof(argv[5]))+200)/h);auto force=[&](){
  for(int i=1;i<last;i++){
   double r=i*h,x[B],g[B],y[B],b[B],c[B];int o=i*B;
   for(int j=0;j<B;j++)x[j]=u[o+j]/r;
   V[i]=grad(x,g);
   if(mode){
    flip(x,y);V[i]=.5*(V[i]+grad(y,b));flip(b,c);
    for(int j=0;j<B;j++)g[j]=.5*(g[j]+c[j]);
   }
   for(int j=0;j<B;j++){
    int k=o+j;double l=i>1?u[k-2*B]:-u[k];
    local[k]=-r*g[j];a[k]=(-l+16*(u[k-B]+u[k+B])-30*u[k]-u[k+2*B])/(12*h*h)-r*g[j];
   }
  }
 };
 double edge=atof(argv[5]),end=atof(argv[6]),mass=argc>7?atof(argv[7]):-1,K=argc>8?atof(argv[8]):0;
 
 if(mass>=0){
   for(int i=1;i<=N+1;i++) for(int j=0;j<B;j++){
    double d=i*h-60, env=exp(-d*d/(2*12*12))*.01;
    double theta=K*d+4*M_PI*j/5;u[i*B+j]=env*cos(theta);v[i*B+j]=env*(hypot(mass,K)*sin(theta)+K/hypot(mass,K)*d/144*cos(theta));
   }
 }
 vector<double> damp(N+1,1);
 for(int i=1;i<last;i++)if(i*h>edge&&edge>0)damp[i]=exp(-.5*dt*.5*pow((i*h-edge)/200,3));
 auto acc=[&](){
  if(mass<0){force();return;}
  for(int i=1;i<last;i++){
   V[i]=0;
   for(int k=i*B;k<(i+1)*B;k++){
    double l=i>1?u[k-2*B]:-u[k];
    a[k]=(-l+16*(u[k-B]+u[k+B])-30*u[k]-u[k+2*B])/(12*h*h)-mass*mass*u[k];
    V[i]+=.5*mass*mass*pow(u[k]/(i*h),2);
   }
  }
 };
 acc();
 double A[5][5];
 for(int z=0;z<5;z++)for(int j=0;j<5;j++){
   double theta=2*M_PI*(z-j)/5;
   A[z][j]=.4*sin(2*theta)-.8*sin(theta);
 }
 auto current=[&](int i,double *w){
   double s=0;
   for(int j=0;j<B;j+=5)for(int z=0;z<5;z++){
     double y=0;
     for(int k=0;k<5;k++)y+=A[z][k]*u[i*B+j+k];
     s+=w[j+z]*y;
   }
   return s;
 };
 double IT=0,oldT=0;double IF=0,oldIF=0;
 double intF=0,oldF=0,work=0,C=4*M_PI/B;
 int cut=lround(200/h);
 printf("time E50 E100 E200 Etot flux200 intflux200 work I IF T\n");
 for(int t=0;t<=lround(end/dt);t++){
    auto derivative=[&](int k,int i){
     return (((i>1?u[k-2*B]:-u[k])-u[k+2*B]+8*(u[k+B]-u[k-B]))/(12*h)-u[k]/(i*h));
    };
    double F=0;
    for(int k=cut*B;k<(cut+1)*B;k++) F-=C*v[k]*derivative(k,cut);
    if(t)intF+=dt*.5*(F+oldF);
    oldF=F;
    double IFnow=-C/(12*h)*(16*current(cut,&u[(cut+1)*B])-current(cut-1,&u[(cut+1)*B])-current(cut,&u[(cut+2)*B]));
    if(t)IF+=.5*dt*(IFnow+oldIF);
    oldIF=IFnow;
    double Tnow=0;
    for(int i=1;i<=cut;i++)Tnow+=current(i,&local[i*B]);
    Tnow*=C*h;
    if(t)IT+=dt*.5*(Tnow+oldT);
    oldT=Tnow;
    if(t%lround(2/dt)==0){
     double e=0;
     printf("%.6f",t*dt);
     for(int i=1;i<last;i++){
       double r=i*h,y=V[i]*r*r;
       for(int k=i*B;k<(i+1)*B;k++)y+=.5*(pow(derivative(k,i),2)+v[k]*v[k]);
       y*=C*h;
       if(i==cut||i==cut/2||i==cut/4)printf(" %.12g",e+y/3);
       e+=y*(i%2?4:2)/3;
     }
     double I=0;
     for(int i=1;i<=cut;i++) I+=current(i,&v[i*B]);
     printf(" %.14g %.14g %.14g %.14g %.14g %.14g %.14g\n",e,F,intF,work,C*h*I,IF,IT);fflush(stdout);
    }
    for(int i=1;i<last;i++){
     double D=damp[i],w=0;
     for(int k=i*B;k<(i+1)*B;k++){
       w+=v[k]*v[k];v[k]=v[k]*D+.5*dt*a[k];u[k]+=dt*v[k];
     }
     work+=C*h*.5*w*(1-D*D);
    }
    acc();
    for(int i=1;i<last;i++){
      double D=damp[i],w=0;
      for(int k=i*B;k<(i+1)*B;k++){
       v[k]+=.5*dt*a[k];w+=v[k]*v[k];v[k]*=D;
      }
      work+=C*h*.5*w*(1-D*D);
    }
 }
}
