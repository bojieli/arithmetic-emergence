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
 int N=lround(1100/h),L=(N+2)*B;
 vector<double>u(L),v(L),a(L),V(N+1),q(L),p(L);double om,E;
 FILE*f=fopen(argv[4],"rb");if(!f||fread(&om,8,1,f)!=1||fread(&E,8,1,f)!=1||fread(q.data(),8,L,f)!=L||fread(p.data(),8,L,f)!=L)return 2;
 for(int i=0;i<L;i++){u[i]=q[i]*h*(i/B);v[i]=p[i]*h*(i/B);}
 auto force=[&](){
  for(int i=1;i<N;i++){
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
 force();
 for(int t=0;t<=lround(800/dt);t++){
  if(t%lround(1/dt)==0){
   double e=0,err=0,norm=0,r1=0,cr=0,ci=0;
   for(int i=1;i<=lround(80/h);i++){
    double r=i*h,w=4*M_PI*r*r*h/75*(i==lround(80/h)?1:i%2?4:2),x[B],y[B];e+=w*V[i];
    for(int j=0;j<B;j++)x[j]=u[i*B+j]/r;
    flip(x,y);
    for(int j=0;j<B;j++){
     int k=i*B+j;
     double b=((i>1?u[k-2*B]:-u[k])-u[k+2*B]+8*(u[k+B]-u[k-B]))/(12*h*r)-x[j]/r;
     e+=w*(b*b+v[k]*v[k]/(r*r))*.5;
     double mean=0;for(int z=0;z<5;z++)mean+=.2*q[k-j%5+z];
     double ref=mean+(q[k]-mean)*cos(t*dt*om)+p[k]/om*sin(t*dt*om);
     err+=w*pow(x[j]-ref,2);norm+=w*pow(p[k]/om,2);r1+=w*pow((x[j]-y[j])/2,2);
     cr+=w*x[j]*(q[k]-mean);ci+=w*x[j]*p[k]/om;
    }
   }
   printf("%g %.12g %.12g %.12g %.12g %.12g\n",t*dt,e/E,sqrt(err/norm),sqrt(r1/norm),cr/norm,ci/norm);
  }
  for(int k=B;k<N*B;k++){v[k]+=.5*dt*a[k];u[k]+=dt*v[k];}
  force();
  for(int k=B;k<N*B;k++)v[k]+=.5*dt*a[k];
 }
}
