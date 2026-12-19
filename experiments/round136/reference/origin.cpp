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
int main(int argc,char**argv){
 int d=atoi(argv[1]),q=atoi(argv[2]),a=atoi(argv[3]),b=atoi(argv[4]),sign=atoi(argv[5]),law=atoi(argv[6]);
 double gam=atof(argv[7]),beta=sign*.6,G=sign?1.25:1,e=1./d,k=K*e*e,h=1+K-k,dt=.2*e;
 int nt=40*d,range=law?14:15,L=atoi(argv[8])*5*d,B=L/2+range;
 double ca=atof(argv[9]),wave=.22*sign;
 if(argc>10)nt=atoi(argv[10]);
 Tile tile(a,b,q,gam); State init; init.x=tile.initial;
 array<Z,N> psi;double norm2=0,omega=sqrt(H*(1+r*r)*.5*K*(5-sqrt(5.))/2);
 for(int i=0;i<N;i++){
  int x=i/125,y=i/25%5,z=i%5;
  psi[i]=polar(q&&y?(sqrt(5.)-1)/4:1.,delta*mod(q?2*(z-q*x*y):2*z+y));
  init.x[i]+=.1*psi[i].real();init.v[i]=.1*omega*psi[i].imag();norm2+=norm(psi[i]);
 }
 using Row=array<double,125>;
 vector<Row> u(2*B+1),p=u,F=u,v=u;
 using Mean=array<double,25>;
 vector<Mean> av(2*B+1),S=av,bs=av,bp=av,src=av;
 auto ii=[](int i,int t){return i/25*125+(i/5%5)*25+5*t+i%5;};

 auto shape=[](double x,double radius){
  if(abs(x)>=radius)return pair<double,double>(0,0);
  double t=tau*x/(4*radius),f=cos(t),sq=f*f,p4=sq*sq,p8=p4*p4;
  return pair<double,double>(p8*p8,-4*tau/radius*sin(t)*p8*p4*sq*f);
 };
 for(int w=range;w<range+L;w++){
  double X=(w-B)*dt;auto l=shape(X+5,2.5),m=shape(X-5,2.5),s=shape(X,2);
  for(int i=0;i<125;i++){
   int x=i/25,y=i/5%5,z=i%5;
   double A=.25*(x==a&&y==0)*cos(delta*z),D=.25*(y==b)*cos(delta*mod(z+w-B));
   Z probe=ca*s.first*psi[ii(i,mod(w-B))]*polar(1.,wave*X);
   u[w][i]=A*l.first+D*m.first+probe.real();
   p[w][i]=(c*(-A*l.second+D*m.second)+hypot(omega,c*wave)*probe.imag())/H;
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
 auto read=[&](int tick){
  Z zn{},zc{};double mass=0,xm=0;
  for(int w=range;w<L+range;w++){
   int t=mod(w-B);Z amp{};double neutral=0;
   for(int i=0;i<125;i++){double x=u[w][i];neutral+=x/125.;amp+=x*conj(psi[ii(i,t)])*(10/norm2);}
   zn+=polar(dt/20,-delta*t)*neutral;zc+=polar(dt/20,-delta*t)*norm(amp);
   mass+=dt*norm(amp);xm+=dt*norm(amp)*(w-B)*dt;
  }
  cout<<setprecision(17)<<tick<<' '<<peak<<' '<<zn.real()<<' '<<zn.imag()<<' '<<zc.real()<<' '<<zc.imag()<<' '<<mass<<' '<<(mass>1e-15?xm/mass:0)<<endl;
 };
 for(int n=0;n<=nt;n++){
  int lo=0,hi=2*range+L-1;
  for(int j=0;j<range;j++){u[j]=u[j+L];u[j+range+L]=u[j+range];}
  double gn=g[n%4],gn1=g[(n+1)%4];
  for(int w=lo;w<=hi;w++)for(int j=0;j<25;j++){
   double t=0;for(int l=5*j;l<5*j+5;l++){t+=u[w][l];peak=max(peak,abs(e*gn*u[w][l]));}
   av[w][j]=t*.2;
  }
  if(peak>1)abort();
  if(argc>10 && n<2){fwrite(u.data()+range,sizeof(Row),L,stdout);if(n==1)break;}
  if(argc==10&&(n==0||n==12*d||n==24*d||n==32*d||n==nt))read(n);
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
}
