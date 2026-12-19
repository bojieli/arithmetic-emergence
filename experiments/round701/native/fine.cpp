#include <cmath>
#include <iostream>
#include <fstream>
#include <iomanip>
using namespace std;
using field=double[125][808];
field X,Y,B,A;
int idx[125][5];
double R[808],iv[808],damp[808];
int main(int argc,char** argv){
 string path=argv[1]; int h=atoi(argv[2]);double dt=atof(argv[3]);int end=round(atof(argv[4])/dt),n=800/h;
 ifstream f(path+".bin",ios::binary);
 ofstream out(path+".raw",ios::binary);
 f.read((char*)idx,sizeof(idx));
 for(auto arr:{X,Y})for(int c=0;c<125;c++)f.read((char*)arr[c],(n+1)*8);
 if(!f)return 1;
 for(int k=1;k<=n;k++){
 R[k]=h*k;iv[k]=1/R[k];damp[k]=.25*dt*pow(max(0.,(R[k]-400)/400),3);}
 auto x=X,y=Y;cout<<setprecision(13);
 for(int t=0;t<=end;t++){
 bool sample=t%int(round(2/dt))==0;
 for(int c=0;c<125;c++)for(int k=1;k<=n;k++)B[c][k]=x[c][k]*(2+x[c][k]*iv[k]);
 double E=0,Em=0,carrier=0,sine=0,mean=0,near[3]={};
 for(int c=0;c<125;c++){
 auto u=x[c],v=y[c];auto d=idx[c];
 u[n+1]=u[n];u[n+2]=u[n-1];
 auto g=[&](int k){return (4*B[c][k]-B[d[1]][k]-B[d[2]][k]-B[d[3]][k]-B[d[4]][k])*.125;};
 for(int k=1;k<=n;k++){
 double lap=((k==1?u[k]:-u[k-2])+16*(u[k-1]+u[k+1])-30*u[k]-u[k+2])/(12*h*h);
 A[c][k]=lap-.5*(1+u[k]*iv[k])*g(k);
 }
 if(sample){
 for(int k=1;k<=150/h;k++){
 double p=t?(u[k]-v[k])/dt+.5*dt*A[c][k]:v[k];
 double dr=((k==1?-u[k]:u[k-2])+8*(u[k+1]-u[k-1])-u[k+2])/(12*h)-u[k]*iv[k];
 double en=.5*(p*p+dr*dr)+B[c][k]*g(k)/8;
 for(int j=0;j<3;j++)if(R[k]<=50*(j+1))near[j]+=en;
 if(R[k]<=100)Em+=en*R[k]*R[k];
 }
 int k=10/h;
 carrier+=u[k]*cos(4*M_PI*c/5)*(c<25?1.9021130325903068:.5877852522924738);
 sine+=u[k]*sin(4*M_PI*c/5)*(c<25?1.9021130325903068:.5877852522924738);
 mean+=u[k];
 }
 }
 if(sample){
 cout<<t*dt<<" "<<carrier/125<<" "<<sine/125<<" "<<mean/1250;
 for(double z:near)cout<<" "<<z*4*M_PI*h/125;
 cout<<" "<<sqrt(Em/near[1])<<"\n";

 for(int c=0;c<125;c++)for(int k:{10/h,150/h,400/h}){
 auto u=x[c],v=y[c];
 float row[]={float(u[k]),float(t?(u[k]-v[k])/dt+.5*dt*A[c][k]:v[k]),float((u[k-2]+8*(u[k+1]-u[k-1])-u[k+2])/(12*h)-u[k]*iv[k])};
 out.write((char*)row,sizeof(row));}
 }
 if(t)for(int c=0;c<125;c++)for(int k=1;k<=n;k++)y[c][k]=(2*x[c][k]-(1-damp[k])*y[c][k]+dt*dt*A[c][k])/(1+damp[k]);
 else for(int c=0;c<125;c++)for(int k=1;k<=n;k++)y[c][k]=x[c][k]+dt*(y[c][k]+.5*dt*A[c][k]);
 swap(x,y);
 }
}
