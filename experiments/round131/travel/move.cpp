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
 int nt=(sign?20:16)*d,range=law?14:15,pad=abs(ceil(beta*c*nt))+65,B=range*nt+pad;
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
 for(int side:{-1,1}){
  State state=init;
  double stride=-G*beta*dt*side/c;
  int m=max(1,int(ceil(abs(stride)/.006)));
  for(int w=0;w<=B;w++){
   if(w&&sign)for(int j=0;j<m;j++)step(state,tile,stride/m);
   for(int i=0;i<125;i++){
    int l=ii(i,mod(side*w));u[B+side*w][i]=state.x[l];p[B+side*w][i]=G/H*state.v[l];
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
 State ref=init;double peak=0;
 auto read=[&](int tick,int order){
  double center=beta*c*tick;V obs{};Z clk[5]{},cm=0,cr=0,zn=0,zc=0;double rms=0;
  for(int t=0;t<5;t++){
   double xx=(center-t)*.2;int j0=int(floor(xx))-order/2+1;
   for(int j=j0;j<j0+order;j++){
    double fac=1;for(int l=j0;l<j0+order;l++)if(l!=j)fac*=(xx-l)/(j-l);
    for(int i=0;i<125;i++)obs[ii(i,t)]+=fac*u[B+t+5*j][i];
   }
  }
  for(int i=0;i<N;i++){
   int t=i/5%5;rms+=pow(obs[i]-ref.x[i],2)/N;
   clk[t]+=10*obs[i]*conj(psi[i])/norm2;cr+=2*ref.x[i]*conj(psi[i])/norm2;
  }
  for(auto z:clk)cm+=z*.2;
  for(int t=0;t<5;t++)zc+=polar(.4,-delta*t)*arg(clk[t]*conj(cm));
  zn=tile.signal(obs);
  cout<<setprecision(16)<<tick<<' '<<order<<' '<<peak<<' '<<sqrt(rms)<<' '<<arg(cm*conj(cr))<<' '<<abs(cm)<<' '<<zn.real()<<' '<<zn.imag()<<' '<<zc.real()<<' '<<zc.imag()<<' '<<tile.signal(ref.x).real()<<' '<<tile.signal(ref.x).imag()<<endl;
 };
 for(int n=0;n<=nt;n++){
  int lo=range*n,hi=2*B-lo;
  if(n==nt/4||n==nt){read(n,12);read(n,20);if(n==nt)break;}
  for(int j=0;j<8;j++)step(ref,tile,dt/(8*G));
  double gn=g[n%4],gn1=g[(n+1)%4];
  for(int w=lo;w<=hi;w++)for(int j=0;j<25;j++){
   double t=0;for(int l=5*j;l<5*j+5;l++){t+=u[w][l];peak=max(peak,abs(e*gn*u[w][l]));}
   av[w][j]=t*.2;
  }
  if(peak>1)abort();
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
