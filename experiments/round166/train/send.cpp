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
 int nt=200*d,range=law?14:15,L=atoi(argv[8])*5*d,B=L/2+range;
 double ca=atof(argv[9]),wave=.10*sign;
 int mask=atoi(argv[16]);double stride=atof(argv[17]),drift=atof(argv[18]);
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
  double rad=atof(argv[11]),X=(w-B)*dt,om=hypot(omega,c*wave),vel=c2*wave/om,Y=X+vel*30/c;
  if(abs(vel*30/c)+18+2.5>=30)abort();
  auto l=shape(X+30,2.5),m=shape(X-30,2.5);
  double f=abs(Y)<rad?pow(cos(tau*Y/(4*rad)),2):0,df=abs(Y)<rad?-tau/(4*rad)*sin(tau*Y/(2*rad)):0;
  for(int i=0;i<125;i++){
   int x=i/25,y=i/5%5,z=i%5;
   double fs=0,ps=0;
   for(int slot=0;slot<3;slot++){
    if(!((mask>>(2*slot))&3))continue;
    double dist=30+slot*stride;
    auto ll=shape(X+dist,2.5),rr=shape(X-dist,2.5);
    int addr=slot%2?mod(-a):a;
    double left=3.*((mask>>(2*slot))&1)*(x==addr&&y==0)*cos(delta*z+atof(argv[14]));
    double right=3.*((mask>>(2*slot+1))&1)*(y==b)*cos(delta*mod(z+w-B)+atof(argv[15])+slot*drift);
    fs+=left*ll.first+right*rr.first;
    ps+=c*(-left*ll.second+right*rr.second);
   }
   double chirp=atoi(argv[10])? -om*om*om/(30*c*omega*omega):0;Z base=ca*psi[ii(i,mod(w-B))]*polar(1.,wave*Y+.5*chirp*Y*Y),probe=f*base;
   u[w][i]=fs+probe.real();
   p[w][i]=(ps+(om+vel*chirp*Y)*probe.imag()-vel*df*base.real())/H;
  }
 }
 if(d!=8||abs(c*wave/hypot(omega,c*wave)*30)+atof(argv[11])+48*dt+2.5>=30)abort();
 // Within distance 20 from launch center, only the clock has support.
 int center=B-lround(c*wave/hypot(omega,c*wave)*30/dt);
 int span=21*5*d;
 for(auto ptr:{&u,&p}){
  auto &y=*ptr;
  vector<Row> tmp(2*span+1);
  for(int pass=0;pass<24;pass++){
   for(int j=-span;j<=span;j++)for(int i=0;i<125;i++){
    double v=0;for(int h=-2;h<=2;h++)v+=y[center+j+h][i];
    tmp[j+span][i]=v*.2;
   }
   for(int j=-span;j<=span;j++)y[center+j]=tmp[j+span];
  }
 }
 double noise=atof(argv[12]);
 unsigned long long seed=atoi(argv[13]);
 for(int j=range;j<L+range;j++)for(double &x:u[j]){
    unsigned long long t=(seed+=0x9e3779b97f4a7c15ULL);
    t=(t^(t>>30))*0xbf58476d1ce4e5b9ULL;
    t=(t^(t>>27))*0x94d049bb133111ebULL;
    x+=((t^(t>>31))>>63?noise:-noise)/e;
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
 Z h1[5],h2[5];
 for(int i=0;i<5;i++){h1[i]=polar(.4,-delta*i);h2[i]=polar(.4,-2*delta*i);}
 vector<double> U(L),rho(L);
 vector<Z> D(L),R(L);
 vector<double> W{1};
 for(int k=0;k<18;k++){
  vector<double> v(W.size()+4);
  for(int i=0;i<W.size();i++)for(int j=0;j<5;j++)v[i+j]+=.2*W[i];
  W.swap(v);
 }
 double normW=0;for(int j=-80;j<80;j++)normW+=pow(cos(tau*j/320.),16);
 for(double &x:W)x*=normW;
 auto read=[&](int tick){
  double Q=0,M=0,E=0;
  int imax=0;
  for(int j=0;j<L;j++){
   int w=range+j,t=mod(w-B);Z amp{},f{};double neu=0,l=0;
   for(int xy=0;xy<25;xy++){
    Z a{},b{};
    for(int z=0;z<5;z++){
     int i=xy*5+z;double x=u[w][i];neu+=x;f+=x*h1[z];
     a+=x*h2[z];b+=p[w][i]*h2[z];
     amp+=x*conj(psi[ii(i,t)])*(10/norm2);
    }
    l-=imag(conj(a)*b);
   }
   D[j]=f/25.;U[j]=neu/125.;R[j]=amp;rho[j]=l;
   if(norm(R[j])>norm(R[imax]))imax=j;
   Q+=l;M+=(j-L/2)*l;E+=norm(amp);
  }
  int cen=L/2+lround(M/Q);
  cout<<setprecision(17)<<tick*dt<<" "<<peak<<" "<<Q<<" "<<M/Q*dt<<" "<<(imax-L/2)*dt;
  for(int i:{L/2,cen}){
   double z=0,x=0;
   for(int s=-160;s<=160;s++){z+=rho[i+s];x+=norm(R[i+s]);}
   cout<<" "<<z/Q<<" "<<x/E;
  }
  for(int slot:{0,1,-1,2,-2}){
   int mid=L/2+lround(slot*stride*.5/dt);
   Z I{},V{},A{},D1{};double y=0;
   for(int i=-36;i<=36;i++){
    double h=W[i+36];Z v=polar(h,-delta*mod(i));
    I+=v*norm(R[mid+i]);V+=v*U[mid+i];A+=h*D[mid+i];D1+=v*D[mid+i];y+=h*norm(R[mid+i]);
   }
   V*=.01/d;A*=.005/d;D1*=.005/d;
   for(Z u:{I*dt,V,A,D1})cout<<" "<<real(u)<<" "<<imag(u);
   cout<<" "<<y*dt;
  }
  cout<<endl;
 };
 nt=atoi(argv[19]);
 for(int n=0;n<=nt;n++){
  int lo=0,hi=2*range+L-1;
  for(int j=0;j<range;j++){u[j]=u[j+L];u[j+range+L]=u[j+range];}
  double gn=g[n%4],gn1=g[(n+1)%4];
  for(int w=lo;w<=hi;w++)for(int j=0;j<25;j++){
   double t=0;for(int l=5*j;l<5*j+5;l++){t+=u[w][l];peak=max(peak,abs(e*gn*u[w][l]));}
   av[w][j]=t*.2;
  }
  if(peak>1)abort();
  if(n>=26*40&&n%4==0)read(n);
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

