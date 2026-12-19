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
 if(argc>11)nt=atoi(argv[10]);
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
  double X=(w-B)*dt,om=hypot(omega,c*wave),vel=c2*wave/om,Y=X+vel*30/c;
  if(abs(vel*30/c)+18+2.5>=30)abort();
  auto l=shape(X+30,2.5),m=shape(X-30,2.5);
  double f=abs(Y)<18?pow(cos(tau*Y/72),2):0,df=abs(Y)<18?-tau/72*sin(tau*Y/36):0;
  for(int i=0;i<125;i++){
   int x=i/25,y=i/5%5,z=i%5;
   double A=3.0*(x==a&&y==0)*cos(delta*z),D=3.0*(y==b)*cos(delta*mod(z+w-B));
   double chirp=atoi(argv[10])? -om*om*om/(30*c*omega*omega):0;Z base=ca*psi[ii(i,mod(w-B))]*polar(1.,wave*Y+.5*chirp*Y*Y),probe=f*base;
   u[w][i]=A*l.first+D*m.first+probe.real();
   p[w][i]=(c*(-A*l.second+D*m.second)+(om+vel*chirp*Y)*probe.imag()-vel*df*base.real())/H;
  }
 }
 if(d!=8||abs(c*wave/hypot(omega,c*wave)*30)+18+48*dt+2.5>=30)abort();
 // Within distance 20 from launch center, only the clock has support.
 int center=B-lround(c*wave/hypot(omega,c*wave)*30/dt);
 int span=20*5*d;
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
 // The only receiver input at launch is the specified source position Y=0.
 double xpos=-30*c*wave/hypot(omega,c*wave);
 const int reach=20*d, wide=reach-10;
 using Slice=array<Z,25>;
 vector<Slice>A(2*reach+1);
 vector<double>weight(2*reach+1);
 for(int i=-wide;i<=wide;i++)weight[reach+i]=.5+.5*cos((tau/2)*i/wide);
 double vmax=-1e20,vmin=1e20,check=0,qmin=1e20,last=0;
 const double launch=c*c*wave/hypot(omega,c*wave);
 vector<double> prev(nt+1),site(nt+1);
 int known=-1;
 double minimum=1e10;
 auto advance=[&](int n,double gn){
    int loc=B+lround(xpos/dt);
    if(loc-reach<range||loc+reach>=range+L)abort();
    double Qw=0,div=0,current=0;
    for(int j=-wide-5;j<=wide+5;j++){
        int i=loc+j,t=j+reach;
        for(int xy=0;xy<25;xy++){
           Z a{},z{};
           for(int k=0;k<5;k++){a+=h2[k]*u[i][xy*5+k];z+=h2[k]*p[i][xy*5+k];}
           A[t][xy]=a; Qw-=weight[t]*imag(conj(a)*z);
        }
    }
    for(int j=-wide-5;j<=wide;j++){
       int i=loc+j,t=j+reach;
       for(int jump:{1,4,5}){
          double w=weight[t],b=weight[t+jump];
          if(!w&&!b)continue;
          double J=0;
          for(int xy=0;xy<25;xy++){
             double f=jump==5?h:(jump==1?k:0)-(jump==1?.8:.2)*k*gam*(bs[i][xy]+bs[i+jump][xy]);
             J+=f*imag(conj(A[t][xy])*A[t+jump][xy]);
          }
          J*=gn*gn/(e*e);div+=(b-w)*J;current+=(w+b)*.5*jump*dt*J;
       }
    }
    if(!(Qw>0))abort();
    qmin=min(qmin,Qw);
    last=current/Qw;
    vmax=max(vmax,last/c);vmin=min(vmin,last/c);
    auto verify=[&,loc,Qw,div,n](){
       double q=0;
       for(int j=-wide;j<=wide;j++)for(int xy=0;xy<25;xy++){
          Z z{};
          for(int k=0;k<5;k++)z+=h2[k]*p[loc+j][xy*5+k];
          q-=weight[reach+j]*imag(conj(A[reach+j][xy])*z);
       }
       check=max(check,abs(q-Qw-dt*(n?1:.5)*div)/Qw);
    };
    prev[n]=last; site[n]=(loc-B)*dt;
    // Each stored current is only evaluated by the receiver once the data can arrive.
    auto slack=[&](int i){return c*dt*(n-i)-4-4*dt-abs(xpos-site[i]);};
    while(known<n&&slack(known+1)>=0)known++;
    if(known>=0)minimum=min(minimum,slack(known));
    double vel=known<0?launch:prev[known];
    if(abs(vel)>=c||minimum<0)abort();
    xpos+=dt*vel;
    return verify;
 };
 vector<double> fir[3];
 for(int l=0;l<3;l++){
    vector<double> row={1};
    for(int j=0;j<8+2*l;j++){
       vector<double> z(row.size()+4);
       for(int i=0;i<(int)row.size();i++)for(int r=0;r<5;r++)z[i+r]+=.2*row[i];
       row.swap(z);
    }
    double total=0; int m=5*d*(1<<l);
    for(int j=-m;j<m;j++)total+=pow(cos(tau*j/(4*m)),16);
    for(auto &x:row)x*=total;
    fir[l]=row;
 }
 auto read=[&](int tick){
  double Q=0,M=0,neg=0,W=0;int imax=0;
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
   Q+=l;M+=(j-L/2)*l;neg+=max(0.,-l);W+=norm(amp);
  }
  double center=L/2+xpos/dt;
  auto obs=[&](int loc,int rad,int mode){
   Z A{},B1{},V{},I{};double total=0;
   int m=mode==2?int(fir[rad].size()/2):5*d*(1<<rad);
   for(int j=-m;j<m+(mode==2);j++){
    double h=mode==2?fir[rad][j+m]:pow(cos(tau*j/(4*m)),16);Z hk=polar(h,-delta*mod(j));
    int i=(j+loc+L)%L;
    A+=h*D[i];B1+=hk*D[i];V+=hk*U[i];I+=hk*norm(R[i]);total+=h*norm(R[i]);
   }
   Z v=V*A*conj(B1);int ans=(3*int(round(arg(v*v)/delta))+10)%5;
   Z r=I*A*conj(B1);
   cout<<" "<<abs(I)/total<<" "<<arg(r*r)<<" "<<total*dt<<" "<<min(abs(A),abs(B1))*.005/d;
   return min(abs(A),abs(B1))*.005/d>1e-6&&abs(V)*.01/d>1e-12?ans:5;
  };
  int loc=lround(center),ix=floor(center);double frac=center-ix;
  Z v=(1-frac)*R[ix]+frac*R[ix+1];double enclosed=0,share=0;
  for(int j=-20*d;j<=20*d;j++){enclosed+=rho[(loc+j+L)%L];share+=norm(R[(loc+j+L)%L]);}
  cout<<setprecision(17)<<tick*dt<<" "<<peak<<" "<<Q<<" "<<neg/Q<<" "<<xpos<<" "<<(imax-L/2)*dt<<" "<<enclosed/Q<<" "<<share/W<<" "<<arg(v)<<" "<<abs(v);
  for(int mode=0;mode<3;mode++){
   int origin=mode==1?lround(center+4*launch/(c*dt)):loc;
   cout<<" "<<(origin-L/2)*dt;
   for(int r=0;r<3;r++){int k=obs(origin,r,mode);cout<<" "<<k;}
  }
  cout<<" "<<dt*M/Q<<" "<<abs(v)/abs(R[imax])<<" "<<check<<" "<<vmin<<" "<<vmax<<" "<<qmin<<" "<<known<<" "<<minimum<<endl;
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
  if(argc>11 && n<2){fwrite(u.data()+range,sizeof(Row),L,stdout);if(n==1)break;}
  if(n%(d/2)==0)read(n);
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
  auto audit=advance(n,gn);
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
  audit();
  for(int w=lo+range;w<=hi-range;w++)for(int i=0;i<125;i++)u[w][i]+=dt*p[w][i]/(gn*gn1);
 }
}

