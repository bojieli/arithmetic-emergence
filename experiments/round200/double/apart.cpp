#include <fstream>
#include <vector>
#include <algorithm>
#include "tile.inc"
const double c2=H*(1+K)*(1+r*r)/2,c=sqrt(c2),delta=tau/5;
int mod(int w){return (w%5+5)%5;}
struct State{V x{},v{};};
void step(State& u,Tile& tile,double dt){
 auto add=[&](const V& x,const V& y,double dt){V z;for(int i=0;i<N;i++)z[i]=x[i]+dt*y[i];return z;};
 V k=tile.ode(u.x),a=add(u.v,k,dt/2),l=tile.ode(add(u.x,u.v,dt/2)),b=add(u.v,l,dt/2),m=tile.ode(add(u.x,a,dt/2)),d=add(u.v,m,dt),n=tile.ode(add(u.x,b,dt));
 for(int i=0;i<N;i++){
  u.x[i]+=dt/6*(u.v[i]+2*a[i]+2*b[i]+d[i]);u.v[i]+=dt/6*(k[i]+2*l[i]+2*m[i]+n[i]);
 }
}
int main(){
 cout<<setprecision(17);
 int d,q,a,b,C0,D0,mask,length,nt; double gam,phi,eta,t1,t2,amp,shift;
 while(cin>>d>>q>>a>>b>>C0>>D0>>mask>>length>>nt>>gam>>phi>>eta>>t1>>t2>>amp>>shift){
 double shift2;cin>>shift2;double strength[4];for(double &t:strength)cin>>t;
 int law=1,range=14,L=length*5*d,B=L/2+range;
 double e=1./d,k=K*e*e,h=1+K-k,dt=.2*e;
 using Row=array<double,125>;
 vector<Row> u(2*B+1),p=u,F=u,v=u;
 using Mean=array<double,25>;
 vector<Mean> av(2*B+1),S=av,bs=av,bp=av,src=av;

 const double rad=1.35;
 for(int w=range;w<range+L;w++){
  double X=(w-B)*dt;
  for(int slot=0;slot<4;slot++){
   if(!(mask&(1<<slot)))continue;
   int m=1+slot/2,col=m==1?a:C0,row=m==1?b:3*D0%5,dir=slot%2?1:-1;
   double x=X-dir*(3.*m+(m==1?shift:shift2));
   if(abs(x)>=rad)continue;
   double s=tau*x/(4*rad),y=cos(s),f=y*y*y*y,df=-tau/rad*y*y*y*sin(s);
   for(int i=0;i<125;i++){
    int xx=i/25,yy=i/5%5,z=i%5;
    if(dir>0?yy!=row:(xx!=col||yy!=0))continue;
    double v=amp*strength[slot]*cos((m==1?phi:eta)+delta*(m*z+(dir>0?mod(w-B):0))+(dir>0?(m==1?t1:t2):0));
    u[w][i]+=v*f;p[w][i]+=dir*c*v*df/H;
   }
  }
 }
 array<array<int,4>,125> links;
 for(int i=0;i<125;i++){
  int x=i/25,y=i/5%5,z=i%5;
  auto idx=[](int x,int y,int z){return mod(x)*25+mod(y)*5+mod(z);};
  links[i]={idx(x+1,y,z),idx(x-1,y,z),idx(x,y+1,z+q*x),idx(x,y-1,z-q*x)};
 }
 auto lap=[&](const vector<Mean>&f,int w,int j){
  double t=f[w][j];double l=6*t-f[w+1][j]-f[w-1][j];
  for(int z:links[5*j])l-=f[w][z/5];
  return k*l+h*(2*t-f[w-5][j]-f[w+5][j]);
 };

 double peak=0;

 for(int n=0;n<=nt;n++){
  int lo=0,hi=2*range+L-1;
  for(int j=0;j<range;j++){u[j]=u[j+L];u[j+range+L]=u[j+range];}
  double gn=g[n%4],gn1=g[(n+1)%4];
  for(int w=lo;w<=hi;w++)for(int j=0;j<25;j++){
   double t=0;for(int l=5*j;l<5*j+5;l++){t+=u[w][l];peak=max(peak,abs(e*gn*u[w][l]));}
   av[w][j]=t*.2;
  }
  if(peak>1)abort();

  if(n%d==0){
    for(int w=B-2;w<=B+2;w++){
     double z=0;for(double t:av[w])z+=t;
     cout<<z/25<<" ";
    }
  }
  if(n==nt)break;
  for(int w=lo+5;w<=hi-5;w++)for(int j=0;j<25;j++){
   double diff=lap(av,w,j)/C,s=gn*(av[w][j]-diff),t=1/sqrt(1+s*s);
   S[w][j]=s;bs[w][j]=s*t;bp[w][j]=gn*t*t*t;
   for(int l=5*j;l<5*j+5;l++)v[w][l]=u[w][l]-diff;
  }
  const int m=range-5;
  for(int w=lo+m;w<=hi-m;w++)for(int j=0;j<25;j++){
   double mean=0,s=bs[w][j];
   for(int i=5*j;i<5*j+5;i++){
    double x=v[w][i],z=0,den=0;
    for(int l:links[i]){
     double dif=x-v[w][l];z+=(s+bs[w][l/5])*dif;den+=dif*dif;
    }
    z*=k;den*=k;
    for(int l:{-1,1}){
     int jump=law?4:5;
     double f=x-v[w+l][i],f2=x-v[w+l*jump][i],k1=law?.8*k:k,k2=law?.2*k:h;
     z+=k1*(s+bs[w+l][j])*f+k2*(s+bs[w+l*jump][j])*f2;
     den+=k1*f*f+k2*f2*f2;
    }
    F[w][i]=z;mean+=z+.5*bp[w][j]*den;
   }
   double y=S[w][j];src[w][j]=.2*gam*mean-e*e*e*e*y*y*y*y*y/gn;
  }

  for(int w=lo+range;w<=hi-range;w++)for(int j=0;j<25;j++){
   double avJ=0;for(int i=5*j;i<5*j+5;i++)avJ+=F[w][i];
   double f=src[w][j]-lap(src,w,j)/C-.2*gam*avJ;
   for(int i=5*j;i<5*j+5;i++){
    double x=u[w][i],l=6*x-u[w+1][i]-u[w-1][i];
    for(int t:links[i])l-=u[w][t];
    double rhs=gn*gn*(-K*l+(-h*(2*x-u[w-5][i]-u[w+5][i])+gam*F[w][i]+f)/(e*e));
    p[w][i]+=dt*rhs*(n?1:.5);
   }
  }

  for(int w=lo+range;w<=hi-range;w++)for(int i=0;i<125;i++)u[w][i]+=dt*p[w][i]/(gn*gn1);
 }

 cout<<peak<<endl;
 }
}
