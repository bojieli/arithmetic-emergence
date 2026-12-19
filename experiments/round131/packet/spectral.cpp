// Independent finite-box stroboscopic solution in the free sector.
#include <array>
#include <vector>
#include <complex>
#include <cstdio>
#include <iostream>
#include <cmath>
#include <cassert>
#include <algorithm>
using namespace std;
using Z=complex<double>;
using Cell=array<Z,5>;
const double K=.20890894205034952,C=12*(1+K),tau=2*acos(-1.);
const int P=4;
const int times[P]={0,400,1600,7232};
struct Factor{
 int n,cell;double inside[2]={},outside[2]={};
 vector<double> k;
 vector<Cell> coef[2];
 Factor(int n_,int cell_,double q,double speed,double width,Cell shape):n(n_),cell(cell_){
   for(int j=-n/(2*cell);j<n/(2*cell);j++){
     double a=tau*j/n;
     bool keep=fabs(a-q)<.16;
     if(keep)k.push_back(a);
     for(int prev=0;prev<2;prev++){
       Cell z{};
       for(int i=-n/2+1;i<=n/2;i++){
         int r=(i+n)%cell;
         z[r]+=polar(exp(-.5*pow((.2*i+.2*speed*prev)/width,2)),(q-a)*i)*shape[r];
       }
       for(auto&v:z){v/=sqrt(double(n/cell));(keep?inside:outside)[prev]+=norm(v);}
       if(keep)coef[prev].push_back(z);
     }
   }
 }
};
double poly(double z,double a,double b){return z*z*z*z*z-10*z*z*z+a*z-b;}
Cell apply(Cell v,double kx,double ky,double root){
 Cell w;Z e=polar(1.,kx);
 for(int j=0;j<5;j++)w[j]=e*v[(j+1)%5]+conj(e)*v[(j+4)%5]+(2*cos(ky+tau*j/5)-root)*v[j];
 return w;
}
struct State{Cell t[P];};
int main(){
 int m,n,end,top,X;double g,amp,q,v,width,p1,p2;
 cin>>m>>n>>end>>top>>X>>g>>amp>>q>>v>>width>>p1>>p2;
 Cell shape{};for(Z&z:shape){double a,b;cin>>a>>b;z=Z(a,b)*amp;}
 int nx=X?n:m,nw=X?m:n;
 Factor x(nx,5,X?q:0,X?v:0,width,shape),y(m,1,0,0,width,{1.}),w(nw,1,X?0:q,X?0:v,width,{1.});
 Z prev(p1,p2);double lost=0.;
 for(int j=0;j<2;j++){
   double t=0.;
   for(int mask=1;mask<8;mask++)t+=(mask&1?x.outside:x.inside)[j]*(mask&2?y.outside:y.inside)[j]*(mask&4?w.outside:w.inside)[j];
   lost+=t*(j?norm(prev):1.);
 }
 int nxk=x.k.size(),nyk=y.k.size(),nwk=w.k.size();
 vector<State> z(nxk*nyk*nwk);
 auto id=[&](int i,int j,int k){return (i*nyk+j)*nwk+k;};
 double cutoff=.16,maxProject=0.;
 for(int i=0;i<nxk;i++)for(int j=0;j<nyk;j++){
   double a=15-10*cos(tau/5),b=2*(cos(5*x.k[i])+cos(5*y.k[j]));
   double low=sqrt(3-sqrt(9-a/5)),high=sqrt(3+sqrt(9-a/5));
   double edge[6]={-4.,-high,-low,low,high,4.},root[5];
   for(int r=0;r<5;r++){
      double l=edge[r],h=edge[r+1];
      assert(poly(l,a,b)*poly(h,a,b)<0);
      for(int step=0;step<60;step++){
        double c=.5*(l+h);
        if(poly(c,a,b)*(r%2?-1:1)<0)l=c;else h=c;
      }
      root[r]=.5*(l+h);
   }
   Cell vec[5][2];
   for(int h=0;h<2;h++){
      Cell total{};
      for(int r=0;r<5;r++){
         Cell u=x.coef[h][i];
         for(int s=0;s<5;s++)if(r!=s){
           u=apply(u,x.k[i],y.k[j],root[s]);
           for(auto&v:u)v/=root[r]-root[s];
         }
         vec[r][h]=u;
         for(int l=0;l<5;l++)total[l]+=u[l];
      }
      for(int l=0;l<5;l++)maxProject=max(maxProject,abs(total[l]-x.coef[h][i][l]));
   }
   for(int k=0;k<nwk;k++){
     State&state=z[id(i,j,k)];
     for(int r=0;r<5;r++){
       double L=K*(6-root[r]-2*cos(w.k[k]))+6-2*cos(5*x.k[i])-2*cos(5*y.k[j])-2*cos(5*w.k[k]);
       if(top)L=C-L;
       double u=2+.04*(.2*log(84.79318771573914)-.8-L),v=2+.04*(.2*log(35.209983648649875)-.8-L);
       double a=u*u*(v*v-1)-2*u*v+1,b=u+v-u*v*v,c=.5*(a+1-v*v);
       assert(abs(c)<1);
       double angle=acos(c);
       for(int t=0;t<P;t++){
         double ph=times[t]/4*angle,G=sin(ph)/sin(angle);
         Z c0=(cos(ph)+G*(a-c))*w.coef[0][k][0]*y.coef[0][j][0];
         Z c1=G*b*prev*w.coef[1][k][0]*y.coef[1][j][0];
         for(int l=0;l<5;l++)state.t[t][l]+=c0*vec[r][0][l]+c1*vec[r][1][l];
       }
     }
   }
 }
 // Axial density via spectral autocorrelation, summing orthogonal transverse modes.
 for(int d=0;d<3;d++){
  int len=d==0?nxk:d==1?nyk:nwk,dim=d==0?nx:d==1?m:nw,stride=d==0?nyk*nwk:d==1?nwk:1;
  int cells=d==0?5:1;
  vector<State> corr(len);
  for(int at=0;at<(int)z.size();at++){
    int k=at/stride%len;
    for(int l=0;l<len-k;l++){
     for(int t=0;t<P;t++)for(int s=0;s<5;s++)
        corr[l].t[t][s%cells]+=conj(z[at].t[t][s])*z[at+l*stride].t[t][s];
    }
  }
  for(int t=0;t<P;t++){
   double total=0;
   for(int i=0;i<dim;i++){
     double q=corr[0].t[t][i%cells].real();
     for(int l=1;l<len;l++)q+=2*real(polar(1.,tau*l*i/dim)*corr[l].t[t][i%cells]);
     double weight=q/(dim/cells);
     total+=weight;
     printf("P %d %d %d %.17g\n",times[t],d,i,weight);
   }
   printf("M %d %d %.17g %.17g %.17g %.17g\n",times[t],d,total,lost,22*sqrt(lost/total),maxProject);
  }
 }
}
