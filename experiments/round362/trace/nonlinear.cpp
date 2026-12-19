#include <array>
#include <vector>
#include <cmath>
#include <iostream>
#include <algorithm>
#include <iomanip>
using namespace std;
struct P{double q,p;};
int main(int argc,char**argv){
 int l=atoi(argv[1]),n=l*l*l*5,N=atoi(argv[2]);double e=atof(argv[3]),h=1./N;
 auto id=[&](int x,int y,int w,int z){return (((x+l)%l*l+(y+l)%l)*l+(w+l)%l)*5+(z+50)%5;};
 int s[]={-6,-5,-4,-1,1,4,5,6},j[]={-2,1,3,24,24,3,1,-2};
 vector<array<int,24>> ng(n);
 for(int x=0;x<l;x++)for(int y=0;y<l;y++)for(int w=0;w<l;w++)for(int z=0;z<5;z++){
 auto &b=ng[id(x,y,w,z)];
 for(int k=0;k<8;k++){b[3*k]=id(x+s[k],y,w,z);b[3*k+1]=id(x,y+s[k],w,z+s[k]*(argv[4][x%5]-48));b[3*k+2]=id(x,y,w+s[k],z);}
 }
 double v[10]={};
 for(int sign:{1,-1}){
 vector<P>q(n),y(n),sum(n),rhs(n);q[0].q=e*sign;q[1].q=-e*sign;
 for(int t=0;t<N;t++)for(int a=0;a<4;a++){
 auto &u=a?y:q;
 for(int i=0;i<n;i++){
 double x=u[i].q,w=u[i].p,b=tanh(x),g=exp(2*b),lap=-156*x;
 auto &m=ng[i];
 for(int k=0;k<8;k++)lap+=j[k]*(u[m[3*k]].q+u[m[3*k+1]].q+u[m[3*k+2]].q);
 rhs[i]={g*w,lap/25-(1-b*b)*g*w*w};}
 for(int i=0;i<n;i++){
 if(!a)sum[i]=q[i];
 double r=h*(a==0||a==3?1:2)/6;
 sum[i].q+=r*rhs[i].q;sum[i].p+=r*rhs[i].p;
 if(a==3)q[i]=sum[i];else{double f=a==2?h:h/2;y[i]={q[i].q+f*rhs[i].q,q[i].p+f*rhs[i].p};}
 }}
 for(int k=0;k<10;k++)v[k]+=sign*q[id(k<5?1:-1,1,0,k%5)].q/(2*e);
 }
 cout<<setprecision(15)<<l<<" "<<N<<" "<<e<<" "<<argv[4];for(double z:v)cout<<" "<<z;cout<<endl;
}
