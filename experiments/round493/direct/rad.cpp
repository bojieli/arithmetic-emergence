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
 int last=lround((fabs(atof(argv[5]))+200)/h);auto force=[&](){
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
    a[k]=(-l+16*(u[k-B]+u[k+B])-30*u[k]-u[k+2*B])/(12*h*h)-r*g[j];
   }
  }
 };
 double edge=atof(argv[5]),end=atof(argv[6]),mass=-1,K=argc>8?atof(argv[8]):0;
 
 if(mass>=0){
   for(int i=0;i<=N+1;i++) for(int j=0;j<B;j++){
    double d=i*h-60, env=exp(-d*d/(2*12*12))*.01;
    u[i*B+j]=env*cos(K*d);v[i*B+j]=env*(hypot(mass,K)*sin(K*d)+K/hypot(mass,K)*d/144*cos(K*d));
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

 double C=0,work=0; FILE *hist=argc==8?fopen(argv[7],"wb"):nullptr;
 for(int t=0;t<=lround(end/dt);t++){
   if(hist && t*dt<=200 && t%lround(.5/dt)==0){
     fwrite(u.data(),8,(lround(230/h)+2)*B,hist);
     fwrite(v.data(),8,(lround(230/h)+2)*B,hist);
   }
   if(t%lround(.5/dt)==0){
     printf("%g",t*dt);
     for(double R:{0.,12.,35.}){
       double real=0,im=0;
       for(int i=1;i<=(R==0?1:lround(R/h));i++)
        for(int x=0;x<(R==0?1:5);x++){
         double weight=0;
         for(int z=0;z<5;z++)weight+=q[i*25+x*5+z]*cos(4*M_PI*z/5)*i*h;
         for(int z=0;z<5;z++){
            double val=u[i*25+x*5+z]*weight;
            real+=val*cos(4*M_PI*z/5);im+=val*sin(4*M_PI*z/5);
         }
        }
       printf(" %.13g %.13g",real,im);
     }
     printf("\n");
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
