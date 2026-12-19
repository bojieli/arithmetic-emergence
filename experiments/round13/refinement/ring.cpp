#include <cmath>
#include <cstdio>
#include <vector>
#include <array>
#include <algorithm>
#include <cstdlib>
using namespace std;
struct C {
 double a,b;
 C operator+(C z)const{return {a+z.a,b+z.b};}
 C operator-(C z)const{return {a-z.a,b-z.b};}
 C operator*(double t)const{return {a*t,b*t};}
 double norm()const{return a*a+b*b;}
};
using V=vector<C>;
int main(int argc,char**argv){
 int N=atoi(argv[1]),m=atoi(argv[2]),sign=atoi(argv[3]),T=atoi(argv[4]),n=N+2,L=n*n*n,K=atoi(argv[7]);
 double off=atof(argv[8]),R=atof(argv[5]),eps=atof(argv[6]);
 double H=atof(argv[11]),kin=1/(H*H),B=atof(argv[9]),speed=atof(argv[10]);
 V u(L),v(L),s(L),f(L),q(L),qt(L),qs(L),acc(L);
 vector<double> en(L);
 int step[3]={1,n,n*n};
 auto d=[&](int i){return (i-(N+1)*.5)*H;};
 auto at=[&](int x,int y,int z){return x+n*(y+n*z);};
 vector<C> poly;
 for(int j=0;j<=K;j++)poly.push_back({R*cos(2*M_PI*j/K),R*sin(2*M_PI*j/K)});
 for(int iz=1;iz<=N;iz++)for(int iy=1;iy<=N;iy++)for(int ix=1;ix<=N;ix++){
   double x=d(ix),y=d(iy),z=d(iz)-off,r=sqrt(x*x+y*y),l=sqrt(r*r+z*z),theta=0;
   double D=hypot(r-R,z),amp=D/sqrt(1.8+D*D);
   auto norm=[&](C a){return sqrt((a.a-x)*(a.a-x)+(a.b-y)*(a.b-y)+z*z);};
   double la=norm(poly[0]);
   for(int j=0;j<K;j++){
     C a=poly[j],b=poly[j+1];double lb=norm(b);
     double det=-z*(a.a*b.b-a.b*b.a);
     double dd=l*la*lb+(l*l-x*a.a-y*a.b)*lb+(l*l-x*b.a-y*b.b)*la+((a.a-x)*(b.a-x)+(a.b-y)*(b.b-y)+z*z)*l;
     theta+=atan2(det,dd);la=lb;
   }
   theta=sign*theta+eps*sin(1.1*x+.7*y-.5*z)*exp(-D*D/8);
   u[at(ix,iy,iz)]={amp*cos(theta),amp*sin(theta)};
 }
 auto edges=[&](V& q){
  for(int i=1;i<=N;i++)for(int j=1;j<=N;j++){
    int b[]={at(1,i,j),at(i,1,j),at(i,j,1)};
    for(int k=0;k<3;k++){int p=b[k],t=step[k];q[p-t]=q[p];q[p+N*t]=q[p+(N-1)*t];}
  }
 };
 edges(u);
 for(int iz=1;iz<=N;iz++)for(int iy=1;iy<=N;iy++)for(int ix=1;ix<=N;ix++){
   int i=at(ix,iy,iz); q[i]=(u[i+n*n]-u[i-n*n])*(-.5*speed/H);
 }
 vector<array<int,3>> w(L);
 for(int it=0;it<=m*T;it++){
 if(it%(m/4)==0){
    edges(u);
    double E=0,M=0,J=0,rw=0,zw=0,mn=1,ns=0;int count=0,degreeBad=0,charge=0,hits=0;
    vector<int> nodes;
    for(int iz=1;iz<=N;iz++)for(int iy=1;iy<=N;iy++)for(int ix=1;ix<=N;ix++){
      int j=at(ix,iy,iz);C a=u[j];
      double h=a.norm()-1;mn=min(mn,h+1);M+=.5*B*h+a.a*q[j].b-a.b*q[j].a;h=.5*h*h+q[j].norm();
      for(int t:step)h+=kin*.5*((a-u[j+t]).norm()+(a-u[j-t]).norm());
      en[j]=h;E+=h;
      auto cut=[](C a,C b){int s=(b.b>=0)-(a.b>=0);return (s*(a.a*b.b-a.b*b.a)<0)?s:0;};
      for(int k=0;k<3;k++){
        if((k!=0&&ix==N)||(k!=1&&iy==N)||(k!=2&&iz==N))continue;
        int p=step[(k+1)%3],q=step[(k+2)%3];C b=u[j+p],c=u[j+p+q],e=u[j+q];
        int m=cut(a,b)+cut(b,c)+cut(c,e)+cut(e,a);
        w[j][k]=m;
        if(!m)continue;
        double x=d(ix)+.5*H*(k!=0),y=d(iy)+.5*H*(k!=1),z=d(iz)+.5*H*(k!=2),r=hypot(x,y);
        count++;rw+=r;zw+=z;ns+=z*z;
        if(k==0)J-=m*y; if(k==1)J+=m*x;
        if(k==1&&y==.5*H&&x>0)charge+=m;
      }
    }
    for(int iz=1;iz<N;iz++)for(int iy=1;iy<N;iy++)for(int ix=1;ix<N;ix++){
      int j=at(ix,iy,iz);int g=0;for(int k=0;k<3;k++)g+=abs(w[j][k])+abs(w[j+step[k]][k]);if(g)nodes.push_back(j); if(g!=0&&g!=2)degreeBad++;
    }
    rw/=max(count,1);zw/=max(count,1);double tube=0,smooth=0,mass=0,target=0;
    int components=0;
    vector<int> stack;
    for(int j:nodes){
       if(j<0)continue;
       stack.push_back(j); components++;
       while(!stack.empty()){
          int h=stack.back();stack.pop_back();
          for(int &c:nodes)if(c==h){
             c=-1; hits++;
             for(int k=0;k<3;k++){
               if(w[h][k])stack.push_back(h-step[k]);
               if(w[h+step[k]][k])stack.push_back(h+step[k]);
             }
          }
       }
    }
    for(int iz=1;iz<=N;iz++)for(int iy=1;iy<=N;iy++)for(int ix=1;ix<=N;ix++){
       double r=hypot(d(ix),d(iy))-rw,z=d(iz)-zw;
       int j=at(ix,iy,iz);
       if(r*r+z*z<=9){tube+=en[j]; double dep=max(0.,1.-u[j].norm());mass+=dep*dep;smooth+=dep*dep*d(iz);}
       double rr=r+rw-R,zz=d(iz)-off;
       if(rr*rr+zz*zz<=9)target+=en[j];
    }
    printf("%.2f %.14g %.14g %d %d %d %.8g %.8g %.8g %.8g %.8g %.8g %d %d %.9g %.9g\n",it/double(m),E*H*H*H,M*H*H*H,count,degreeBad,charge,rw,zw,sqrt(max(0.,ns/max(count,1)-zw*zw)),J,tube/E,mn,components,hits,mass>0?smooth/mass:0,target/E);
 }
 if(it==m*T)break;
 for(int st=0;st<4;st++){
    V& vv=st==0?q:qt;V& y=st==0?u:v;edges(y);double a=(st==0||st==3?1.:2.)/(6*m),b=(st==2?1.:.5)/m;
    for(int iz=1;iz<=N;iz++)for(int iy=1;iy<=N;iy++){
      int k=at(1,iy,iz);
      for(int i=k;i<k+N;i++){
        C z=y[i];C t=z*(6*kin-1+z.norm())-(y[i-1]+y[i+1]+y[i-n]+y[i+n]+y[i-n*n]+y[i+n*n])*kin;
        f[i]=vv[i];acc[i]={-t.a+B*vv[i].b,-t.b-B*vv[i].a};
      }
    }
    for(int i=0;i<L;i++){
      s[i]=(st==0?u[i]:s[i])+f[i]*a;
      qs[i]=(st==0?q[i]:qs[i])+acc[i]*a;
      if(st<3){v[i]=u[i]+f[i]*b;qt[i]=q[i]+acc[i]*b;}
    }
 }
 u.swap(s);q.swap(qs);
 }
}
