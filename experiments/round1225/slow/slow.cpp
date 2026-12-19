#include <array>
#include <cmath>
#include <vector>
#include <cstdio>
#include <cstdlib>
#include <algorithm>
using namespace std;
struct vec{double q[4],p[4];};
using Grid=vector<vec>;
double h,delta;
int form,n;
const double B=.95,c=sqrt(B); double m[2]={sin(M_PI/5)/sqrt(2),sin(2*M_PI/5)/sqrt(2)};
inline double Z(double x) {
 if(x<=96||x>=160)return 0;
 double z=(32-abs(x-128))/32;
 return z*z*z*(10+z*(6*z-15));
}
inline double coeff(double x,double t){
 double a=delta*Z(c*t-x),b=delta*Z(c*t+x);
 if(form==2)return (1+2*a)*(1+2*b);
 double rho=1+a+b+(form?a*b:0);
 return rho*rho;
}
void rhs(const Grid& u,Grid& k,double t) {
 const double K=B/(h*h);
 for(int i=0;i<n;i++){
    int l=i?i-1:1,r=i+1<n?i+1:n-2;
    double R=coeff(i*h,t);
    for(int j=0;j<4;j++){
        k[i].q[j]=u[i].p[j];
        k[i].p[j]=K*(u[l].q[j]-2*u[i].q[j]+u[r].q[j])-R*m[j/2]*m[j/2]*u[i].q[j];
    }
 }
}
void add(Grid& z,const Grid& x,const Grid& y,double d){
 for(int i=0;i<n;i++)for(int j=0;j<4;j++){
    z[i].q[j]=x[i].q[j]+d*y[i].q[j];
    z[i].p[j]=x[i].p[j]+d*y[i].p[j];
 }
}
int main(int argc,char**argv) {
 h=atof(argv[1]);delta=atof(argv[2]);form=atoi(argv[3]);
 double L=atof(argv[4]),dt=min(h/4,1/(16*L))/atoi(argv[5]);m[0]*=L;m[1]*=L;
 n=1+lround(384/h);
 Grid state(n),k(n),tmp(n),sum(n);
 for(int i=0;i<n;i++)for(int j=0;j<4;j+=2){
    state[i].q[j]=exp(-.5*pow(i*h*sqrt(L)/12,2));
    state[i].p[j+1]=-m[j/2]*state[i].q[j];
 }
 int ns=lround((delta==0?304.:256.)/dt);
 for(int i=0;i<=ns;i++){
    double t=dt*i;
    if(i%lround(.25/(L*dt))==0){
        printf("%.12g 0",t);for(double a:state[0].q)printf(" %.17g",a);
        puts("");
    }
    if(i==ns)break;
    rhs(state,k,t);
    sum=k;
    add(tmp,state,k,.5*dt);
    rhs(tmp,k,t+.5*dt);
    add(sum,sum,k,2);
    add(tmp,state,k,.5*dt);
    rhs(tmp,k,t+.5*dt);
    add(sum,sum,k,2);
    add(tmp,state,k,dt);
    rhs(tmp,k,t+dt);
    add(sum,sum,k,1);
    add(state,state,sum,dt/6);
 }
}
