#define main previous
#include "../../round858/memory/foldbase.cpp"
#undef main
double D;
int wt[N];
void step5(Row& x,const V&s,int t){
 for(int k=0;k<N;k++){
  auto p=x.f.data()+k*L,q=x.v.data()+k*L;
  for(int i=0;i<L-2;i++){
   double d=lap(p,i);
   if(!i)d*=5./3.;
   else d+=(16*(p[i+1]-p[i-1])-2*(p[i+2]-p[abs(i-2)]))/(12*h*h*i);
   double a=d-s[k*L+i];
   q[i]=t?2*p[i]-q[i]+dt*dt*a:p[i]+dt*(q[i]+.5*dt*a);
  }
 }
 x.f.swap(x.v);
}

double A(double x){
 if(x<=225)return 0;
 if(x>=375)return x-300;
 double u=(x-225)/150;
 return 150*u*u*u*u*(2.5+u*(-3+u));
}
double H(double x){
 if(x<=225)return 0;
 if(x>=375)return .5*(x-300)*(x-300)+150.*150./56.;
 double u=(x-225)/150;
 return 150*150*u*u*u*u*u*(.5+u*(-.5+u/7));
}
double plane(double t,double r){
 if(t+r<=225||t-r>=375)return 0;
 if(!r){double u=(t-225)/150;return -30./150.*u*u*(1-u)*(1-u);}
 return -1.5*(A(t+r)+A(t-r)-(H(t+r)-H(t-r))/r)/(r*r);
}
void moments(Row& F,Row& P,int*weights,double t){
 // Add the incident wave analytically after finding the scattered field centered velocity.
 V b0(3*L),bp(3*L),bm(3*L);
 for(int i=0;i<=lround(68/h)+4;i++){
  b0[i]=plane(t,i*h);bp[i]=plane(t+dt,i*h);bm[i]=plane(t-dt,i*h);
 }

 // Late windows where incoming plane vanishes throughout this region.
 int nr=lround(68/h)+1;
 V out(nr*9),a(N*L),b(N*L),m(N*L),q(N*L);
 for(int j=0;j<N*L;j++){a[j]=F.f[j]*(2+F.f[j]);b[j]=(1+F.f[j])*P.f[j];}
 graph(a,m);graph(b,q);
 auto grad=[&](double* p,int i){return (8*(p[i+1]-p[abs(i-1)])-(p[i+2]-p[abs(i-2)]))/(12*h);};
 for(int k=0;k<N;k++)for(int i=0;i<nr;i++){
  int j=k*L+i;double r=i*h,x=F.f[j],u=P.f[j],g=.5*(1+x)*m[j];
  double *f=&F.f[k*L],*p=&P.f[k*L];
  double fr=grad(f,i),ur=grad(p,i),lap5=i?lap(p,i)+2*ur/r:lap(p,i)*5./3.;
  double ft=(x-F.v[j])/dt+.5*dt*(lap(f,i)-g);
  double ut=(u-P.v[j])/dt+.5*dt*(lap5-.5*u*m[j]-(1+x)*q[j]);
    ut-=.25*dt*b0[i]*m[j];ut-=.5*dt*(1+x)*.125*(4*(1+x)-(4+F.f[idx[k][1]*L+i]+F.f[idx[k][2]*L+i]+F.f[idx[k][3]*L+i]+F.f[idx[k][4]*L+i]))*b0[i];
  ut+=.5*(bp[i]-bm[i])/dt;u+=b0[i];ur+=grad(b0.data(),i);
  double K=.5*(fr*fr+ft*ft),V0=a[j]*m[j]/8,df=u+r*ur;
  double sums[]={K+V0,-fr*ft,K-V0,
     -ft*(u+r*ur/3)-fr*r*ut/3,
     r*(r*ft*ut+fr*df+r*g*u)/3,
     -r*ut*fr-ft*df,
     fr*(u+r*ur/3)+r*(ft*ut-g*u)/3,
     ft*ft,fr*fr};
  for(int l=0;l<9;l++)out[i*9+l]+=weights[k]*sums[l]/125.;
 }
 for(int i=0;i<nr;i++)fwrite(out.data()+i*9+6,8,1,stdout);
}

int main(int argc,char**argv){
 L=atoi(argv[1]);h=atof(argv[2]);dt=atof(argv[3]);int T=atoi(argv[4]),nr=ceil(64/h)+1;
 Row F,P;
 if(fread(idx,4,N*5,stdin)!=N*5)return 1;
 for(auto p:{&F.f,&F.v})if(fread(p->data(),8,N*L,stdin)!=N*L)return 2;
 if(fread(wt,4,N,stdin)!=N)return 3;
 V u(N*L),v(N*L),w(N*L),m(N*L),b(N*L),e(N*L),inc(L);
 for(int n=0;n<=lround(T/dt);n++){
  if(n%lround(.2/dt)==0&&n>0){
   moments(F,P,wt,n*dt);
  }
  for(int i=0;i<L;i++)inc[i]=plane(n*dt,i*h);
  for(int k=0;k<N;k++)for(int i=0;i<L;i++){
   int j=k*L+i; double x=F.f[j],p=P.f[j]+inc[i],r=i*h;
   u[j]=x*(2+x);v[j]=(1+x)*p;
  }
  graph(u,m);graph(v,b);
  for(int k=0;k<N;k++)for(int i=0;i<L;i++){
   int j=k*L+i;double x=1+F.f[j],p=P.f[j]+inc[i],r=i*h;
   u[j]=.5*x*m[j];v[j]=.5*p*m[j]+x*b[j];
   
  }
  F.step(u,n);step5(P,v,n);
 }
}
