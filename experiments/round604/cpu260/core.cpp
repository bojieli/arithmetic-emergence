#include <vector>
#include <cstdio>
#include <cmath>
#include <cstdlib>
#include <algorithm>
using namespace std;
int main(int argc,char** argv){
 double h=atof(argv[1]),dt=atof(argv[2]);
 int N=lround(1160/h),L=(N+2)*25,nt=lround(1100/dt);
 vector<double> now(L),old(L),incoming(N+2);
 if(fread(now.data(),8,L,stdin)!=L||fread(old.data(),8,L,stdin)!=L)return 1;
 for(int n=0;n<=nt;n++){
  if(fread(incoming.data(),8,N+2,stdin)!=N+2)return 2;
  if(n%lround(1/dt)==0){
   double y[5];
   for(int j=0;j<5;j++)y[j]=(1.5*now[25+j]-.3*now[50+j]+now[75+j]/30)/h;
   fwrite(y,8,5,stdout);
  }
  int last=min(N,1+int((1160-n*dt)/h)+int((n*dt)/h));
  for(int i=1;i<last;i++){
   double r=i*h,b[25],x[25];int k=25*i;
   for(int j=0;j<25;j++){
    x[j]=now[k+j]/r+incoming[i];
    b[j]=x[j]*(2+x[j]);
   }
   for(int j=0;j<25;j++){
    int a=j/5,z=j%5;
    double g=(1+x[j])*(4*b[j]-b[(j+5)%25]-b[(j+20)%25]-b[5*a+(z+a)%5]-b[5*a+(z+5-a)%5])/16;
    int q=k+j;
    double l=i>1?now[q-50]:-now[q];
    double acc=(-l-now[q+50]+16*(now[q-25]+now[q+25])-30*now[q])/(12*h*h)-r*g;
    old[q]=n?2*now[q]-old[q]+dt*dt*acc:now[q]+dt*old[q]+.5*dt*dt*acc;
   }
  }
  swap(now,old);
 }
}
