#define main previous
#include "../../round858/memory/foldbase.cpp"
#undef main
#include <algorithm>
int wt[N];
constexpr double cuts[]={12,24,36,48,64,80,96,120,160,220,320,480,720,960,1.e8};
constexpr int bins=sizeof(cuts)/sizeof(*cuts),cols=8;
void measure(V&data,double t){
 constexpr double nodes[]={-.8611363115940526,-.3399810435848563,.3399810435848563,.8611363115940526},wg[]={.34785484513745385,.6521451548625461,.6521451548625461,.34785484513745385};
 double acc[4][bins][cols]={};
 int b=0;
 for(int i=1;i<L-2;i++){
  double r=i*h;
  if(r*.712768189823743>cuts[b])b++;
  double V0=data[L+i],K=data[2*L+i],G=data[3*L+i],H=data[4*L+i],v=data[5*L+i],g=data[6*L+i],k=K-v*v,s=G-g*g,a=H-v*g;
  if(K+G+V0==0)continue;
  for(int m=0;m<4;m++){
   double w=(m+1)*150,lo=max(-1.,(t-225-w)/r),hi=min(1.,(t-225)/r),d=hi-lo;
   auto o=acc[m][b];
   if(!m){
    o[4]+=h*r*r*(.5*(k+s)+V0);
    o[5]+=h*r*r*(-a);
    o[6]+=h*r*r*r*r*(.5*(k+s)+V0);
    o[7]+=h*r*r*(.5*(K+G)+V0);
   }
   if(d<=0)continue;
   for(int j=0;j<4;j++){
    double mu=lo+.5*(1+nodes[j])*d,u=(t-225-r*mu)/w;
    double weight=.25*h*wg[j]*d*r*r;
    double p=30*u*u*(1-u)*(1-u)/w,pp=60*(1-6*u+6*u*u)/(w*w*w);
    double C=.5*weight*r*r*(1-mu*mu)*pp;
    o[0]+=C*(k+2*mu*a+mu*mu*s);
    o[1]+=C*(v+mu*g)*(v+mu*g);
    o[2]+=weight*p*(K-mu*mu*G-2*V0);
    o[3]+=weight*p*(k-mu*mu*s-2*V0);
   }
  }
 }
 fwrite(acc,8,4*bins*cols,stdout);
}

int main(int argc,char**argv){
 L=atoi(argv[1]);h=atof(argv[2]);dt=atof(argv[3]);int T=atoi(argv[4]);
 Row F;
 if(fread(idx,4,N*5,stdin)!=N*5)return 1;
 for(auto p:{&F.f,&F.v})if(fread(p->data(),8,N*L,stdin)!=N*L)return 2;
 if(fread(wt,4,N,stdin)!=N)return 3;
 V u(N*L),m(N*L);
 int stride=lround(.4/dt);
 for(int n=0;n<=lround(T/dt);n++){
  for(int j=0;j<N*L;j++)u[j]=F.f[j]*(2+F.f[j]);
  graph(u,m);
  bool obs=n%stride==0 && n;
  V data(obs?10*L:0);
  for(int k=0;k<N;k++){
   double w=wt[k]/125.;
   auto p=F.f.data()+k*L;
   for(int i=0;i<L;i++){
    int j=k*L+i;
    double v=u[j]*m[j]/8;
    u[j]=.5*(1+p[i])*m[j];
    if(!obs || !i || i>=L-2)continue;
    double r=(8*(p[i+1]-p[i-1])-p[i+2]+p[abs(i-2)])/(12*h);
    double t=(p[i]-F.v[j])/dt+.5*dt*(lap(p,i)-u[j]);
    double z[]={u[j],v,t*t,r*r,t*r,t,r,p[i]*p[i],p[i]*t,p[i]*r};
    for(int l=0;l<10;l++)data[l*L+i]+=w*z[l];
   }
  }
  if(obs)measure(data,n*dt);
  F.step(u,n);
 }
}
