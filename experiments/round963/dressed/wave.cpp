#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <vector>
using namespace std;
constexpr int N=125;
using V=vector<double>;
int L,idx[N][5]; double dt,h;
inline double lap(double *p,int i){
 if(!i)return (32*p[1]-30*p[0]-2*p[2])/(4*h*h);
 double u=p[i],l=p[i-1],ll=p[abs(i-2)],r=p[i+1],rr=p[i+2];
 return ((16*(l+r)-30*u-ll-rr)+((16*r-16*l)-(2*rr-2*ll))/i)/(12*h*h);
}
struct Row{
 V f,v;
 Row():f(N*L),v(N*L){}
 void step(V&src,int t){
  for(int k=0;k<N;k++){
   auto p=f.data()+k*L,q=v.data()+k*L,r=src.data()+k*L;
   for(int i=0;i<L-2;i++){
    double a=lap(p,i)-r[i];
    q[i]=t?2*p[i]-q[i]+dt*dt*a:p[i]+dt*(q[i]+.5*dt*a);
   }
  }
  f.swap(v);
 }
 void save(){for(int k=0;k<N;k++)fwrite(&f[k*L],8,1,stdout);}
};
void graph(V&src,V&dst){
 for(int k=0;k<N;k++){
  const double *a=src.data()+k*L,*b=src.data()+idx[k][1]*L,*c=src.data()+idx[k][2]*L,*d=src.data()+idx[k][3]*L,*e=src.data()+idx[k][4]*L;
  double *r=dst.data()+k*L;
  for(int i=0;i<L;i++)r[i]=(4*a[i]-b[i]-c[i]-d[i]-e[i])*.125;
 }
}
int main(int argc,char**argv){
 L=atoi(argv[1]);h=atof(argv[2]);dt=atof(argv[3]);int T=atoi(argv[4]);
 int n=2*atoi(argv[5]);
 vector<Row> fields(2+2*n);Row source;
 if(fread(idx,4,625,stdin)!=625)return 1;
 for(int j=0;j<2;j++)for(auto a:{&fields[j].f,&fields[j].v})if(fread(a->data(),8,N*L,stdin)!=N*L)return 2;
 for(auto a:{&source.f,&source.v})if(fread(a->data(),8,N*L,stdin)!=N*L)return 2;
 V u(N*L),v(N*L),m(N*L),s(N*L);
 vector<V> inc(n,V(N*L)),minc(n,V(N*L));
 for(int t=0;t<=lround(T/dt);t++){
  bool obs=t%lround(1./dt)==0;
  auto &p=source.f;
  // primitive of piecewise-linear s times the field
  for(int k=0;k<N;k++){
   double *a=p.data()+L*k,*b=u.data()+L*k;b[0]=0;
   for(int i=1;i<L;i++)b[i]=b[i-1]+.5*((i-1)*a[i-1]+i*a[i]);
  }
  for(int d=0;d<n;d+=2){
   double D=atof(argv[6+d/2])/.712768189823743/h;
   auto&X=inc[d+1];auto&av=inc[d];
   for(int i=0;i<L;i++)av[i]=0;
   for(int k=0;k<N;k++){
    double *a=p.data()+k*L,*b=u.data()+k*L;
    auto F=[&](double x){int i=int(x);if(i>=L-1)return b[L-1];double z=x-i;return b[i]+z*(i*a[i]+.5*z*((i+1)*a[i+1]-i*a[i]));};
    for(int i=0;i<L;i++){
     double q=i?(F(D+i)-F(abs(D-i)))/(2*D*i):a[int(D)]+(D-int(D))*(a[int(D)+1]-a[int(D)]);
     X[k*L+i]=q;av[i]+=q/N;
    }
   }
   for(int k=1;k<N;k++)for(int i=0;i<L;i++)av[k*L+i]=av[i];
   graph(X,minc[d+1]);
   if(obs)fwrite(av.data(),8,L,stdout);
  }
  for(int i=0;i<N*L;i++)u[i]=p[i]*(2+p[i]);
  graph(u,m);
  for(int i=0;i<N*L;i++)s[i]=.5*(1+p[i])*m[i];
  source.step(s,t);
  if(obs)for(auto &field:fields)field.save();
  for(int j=0;j<2;j++){
   auto&f=fields[j].f;
   for(int i=0;i<N*L;i++)u[i]=f[i]*(2+f[i]);
   graph(u,m);
   for(int d=0;d<n;d+=2){
    Row &Y=fields[2+j*n+d], &Z=fields[3+j*n+d];
    V &B=inc[d], &C=inc[d+1], &MC=minc[d+1];
    if(obs){
     for(int k=0;k<N;k++)fwrite(&B[k*L],8,1,stdout);
     for(int k=0;k<N;k++){double z=C[k*L]-B[k*L];fwrite(&z,8,1,stdout);}
    }
    static V H(N*L),g(N*L),T(N*L);
    for(int i=0;i<N*L;i++){
     double r=f[i]+Y.f[i]+B[i];
     H[i]=1+r;u[i]=r*(2+r);
    }
    graph(u,g);
    for(int i=0;i<N*L;i++){
     T[i]=Z.f[i]+C[i]-B[i];u[i]=H[i]*T[i];
    }
    graph(u,v);
    for(int i=0;i<N*L;i++)s[i]=.5*g[i]*T[i]+H[i]*v[i]-MC[i];
    Z.step(s,t);
    for(int i=0;i<N*L;i++)s[i]=.5*(g[i]*H[i]-(1+f[i])*m[i]);
    Y.step(s,t);
   }
   for(int i=0;i<N*L;i++)s[i]=.5*(1+f[i])*m[i];
   fields[j].step(s,t);
  }
 }
}
