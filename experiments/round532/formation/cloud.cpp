#include <cmath>
#include <fstream>
#include <iostream>
#include <iomanip>
#include <cassert>
using namespace std;

constexpr int N=5504,M=125;
using row=double[N];
row x[M],v[M],a[M],b[M],g[M],xt[M],ft[M],gg[M];
int nn[M][6];double T[5][5];double pre[2][5504][25];
int id(int i,int j,int z){return ((i+5)%5*5+(j+5)%5)*5+(z+5)%5;}
int n;
void flip(row*x,row*y){
 for(int c=0;c<M;c+=5)for(int z=0;z<5;z++)for(int i=1;i<=n;i++)
 y[c+z][i]=T[z][0]*x[c][i]+T[z][1]*x[c+1][i]+T[z][2]*x[c+2][i]+T[z][3]*x[c+3][i]+T[z][4]*x[c+4][i];
}
row r,ir,damp;
void force(row*x,row*y){
 for(int c=0;c<M;c++)for(int i=1;i<=n;i++)b[c][i]=x[c][i]*(2+x[c][i]*ir[i]);
 for(int c=0;c<M;c++){auto d=nn[c];for(int i=1;i<=n;i++)
 y[c][i]=-(1+x[c][i]*ir[i])*(6*b[c][i]-b[d[0]][i]-b[d[1]][i]-b[d[2]][i]-b[d[3]][i]-b[d[4]][i]-b[d[5]][i])/16;}
}
int main(int argc,char**argv){
 
 bool wy=string(argv[2])=="w",rev=string(argv[3])=="rev";
 double eps=atof(argv[4]),dt=atof(argv[5]),h=atof(argv[6]),end=atof(argv[7]),edge=atof(argv[8]);
 int seed=atoi(argv[9]);double p=2*M_PI/5;
 double width=atof(argv[10]),drag=atof(argv[11]);
 n=round((edge+width)/h);
 ifstream in(argv[1],ios::binary);
 for(int i=1;i<=n;i++){r[i]=h*i;ir[i]=1/r[i];damp[i]=exp(-dt*drag*.5*pow(max(0.,(r[i]-edge)/width),3));}
 for(int i=0;i<5;i++)for(int j=0;j<5;j++)for(int z=0;z<5;z++){
 int c=id(i,j,z),idx=0;
 for(int l:{-1,1}){nn[c][idx++]=id(i+l,j,z);nn[c][idx++]=id(i,j+l,z+i*l);nn[c][idx++]=id(i,j,z);}
 in.read((char*)(x[c]+1),n*sizeof(double));assert(in);}
 cout<<"t local coherent10 coherent30 coherent50 E50 E100 rms100 D100 one Uc Fc Us Fs sigma10 sigma30 sigma50\n";
 for(int t=0;t<=round(end/dt);t++){
 force(x,g);
 if(rev){flip(x,xt);force(xt,ft);flip(ft,gg);}
 for(int c=0;c<M;c++){
 auto u=x[c]; u[n+1]=u[n];u[n+2]=u[n-1];
 for(int k=1;k<=n;k++)a[c][k]=((k==1?u[k]:-u[k-2])+16*(u[k-1]+u[k+1])-30*u[k]-u[k+2])/(12*h*h)+(rev?.5*(g[c][k]+gg[c][k]):g[c][k]);
 if(t)for(int k=1;k<=n;k++)v[c][k]=(v[c][k]+dt*.5*a[c][k])*damp[k];
 }
 if(t%int(round(2/dt))==0){
 cout<<setprecision(13)<<t*dt;
 int k=round(10/h);
 double local=0;
 for(int z=0;z<5;z++)local+=x[id(0,0,z)][k]*cos(2*p*z);
 cout<<" "<<local/5;
 for(double rad:{10.,30.,50.}){
  int k=round(rad/h); double first=0;
  for(int i=0;i<5;i++)for(int j=0;j<5;j++)for(int z=0;z<5;z++){
   double factor=(i==0?1.9021130325903068:.5877852522924738);
   int c=id(i,j,z);
   first+=x[c][k]*factor*cos(2*p*z);
  }
  cout<<" "<<first/M;
 }
 assert(!rev);
 double energy=0,moment=0,core=0;
 for(int k=1;k<=round(100/h);k++){
 double en=0;
 for(int c=0;c<M;c++){
 int j=c+(c/5%5==4?-20:5);
 core+=pow(x[c][k]-x[j][k],2)+pow((v[c][k]-v[j][k])/.4,2);
 auto u=x[c];
 double d=((k==1?-u[k]:u[k-2])-u[k+2]+8*(u[k+1]-u[k-1]))/(12*h)-u[k]*ir[k];
 en+=.5*(d*d+v[c][k]*v[c][k])-.25*(u[k]+r[k])*g[c][k];
 }
 en*=4*M_PI*h/M;
 if(k==round(50/h)||k==round(100/h))cout<<" "<<energy+en*.5;
 double q=en*(k==round(100/h)?.5:1.);
 energy+=q;moment+=q*r[k]*r[k];
 }
 double avg=0;for(int c=0;c<M;c++)avg+=x[c][k]/M;
 cout<<" "<<sqrt(moment/energy)<<" "<<sqrt(core*h/M)<<" "<<x[0][k]-avg;
double Uc=0,Us=0,Fc=0,Fs=0;
double sig[3]={};
for(int kk=1;kk<=round(100/h);kk++){
  double w=r[kk]*exp(-r[kk]*r[kk]/1800);
  double phi=0;
  for(int c=0;c<M;c++){
    phi+=x[c][kk];
    double z=2*p*(c%5);
    double f=(c<25?1.9021130325903068:.5877852522924738);
    double ac=cos(z)*w*f,as=sin(z)*w*f;
    Uc+=x[c][kk]*ac;Us+=x[c][kk]*as;
    Fc+=a[c][kk]*ac;Fs+=a[c][kk]*as;
  }
  for(int j=0;j<3;j++)if(kk==round((10+j*20)/h))sig[j]=phi/M/r[kk];
}
cout<<" "<<Uc/M<<" "<<Fc/M<<" "<<Us/M<<" "<<Fs/M;
for(double z:sig)cout<<" "<<z;
cout<<endl;
 }
 for(int c=0;c<M;c++)for(int k=1;k<=n;k++){
 v[c][k]=v[c][k]*damp[k]+dt*.5*a[c][k];x[c][k]+=dt*v[c][k];}
 }
}
