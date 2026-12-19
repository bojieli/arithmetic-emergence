#include<bits/stdc++.h>
using namespace std;
#include "modes.h"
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
 ifstream in(argv[1],ios::binary);for(auto& arr:pre)in.read((char*)arr,(n+1)*25*sizeof(double));assert(in);
 assert(n+2<N);
 for(int i=1;i<=n;i++){r[i]=h*i;ir[i]=1/r[i];damp[i]=exp(-dt*drag*.5*pow(max(0.,(r[i]-edge)/width),3));}
 for(int z=0;z<5;z++)for(int q=0;q<5;q++)T[z][q]=(z==q)-.8*cos(p*(z-q));
 for(int i=0;i<5;i++)for(int j=0;j<5;j++)for(int z=0;z<5;z++){
 int c=id(i,j,z),idx=0;
 for(int l:{-1,1}){nn[c][idx++]=id(i+l,j,z);nn[c][idx++]=id(i,j+(wy?0:l),z+i*l);nn[c][idx++]=id(i,j+(wy?l:0),z);}
 for(int k=1;k<=n;k++){
 int rr=k;auto U=pre[0][rr];
 double A=0;for(int q=0;q<5;q++)A+=.4*cos(2*p*q)*U[5*i+q];
 double delta=eps*A*cos((seed==2?2:1)*p*j);
 x[c][k]=r[k]*(U[i*5+z]+delta*(seed==1?sin(p*z+.7*i):seed==3?sin(2*p*z):seed==4?1.:cos(2*p*z)));
 v[c][k]=r[k]*pre[1][rr][i*5+z];
 }}
 cout<<"t core whole ucore E50 E100 E200 z0 z1 z2 z3 z4 lo0 lo1 lo2 lo3 lo4 Re0 Im0 Re1 Im1 Re2 Im2 Re3 Im3 Re4 Im4\n";
 for(int t=0;t<=round(end/dt);t++){
 force(x,g);
 if(rev){flip(x,xt);force(xt,ft);flip(ft,gg);}
 for(int c=0;c<M;c++){
 auto u=x[c]; u[n+1]=u[n];u[n+2]=u[n-1];
 for(int k=1;k<=n;k++)a[c][k]=((k==1?u[k]:-u[k-2])+16*(u[k-1]+u[k+1])-30*u[k]-u[k+2])/(12*h*h)+(rev?.5*(g[c][k]+gg[c][k]):g[c][k]);
 if(t)for(int k=1;k<=n;k++)v[c][k]=(v[c][k]+dt*.5*a[c][k])*damp[k];
 }
 if(t%int(round(10/dt))==0){
 double core=0,whole=0,base=0;
 for(int c=0;c<M;c++){int d=c+(c/5%5==4?-20:5);
 for(int k=1;k<=n;k++){
 double amp=pow(x[c][k]-x[d][k],2)+pow((v[c][k]-v[d][k])/.4,2);
 if(r[k]<=100){core+=amp;base+=pow(x[c][k],2);}
 whole+=amp;
 }}
 cout<<setprecision(13)<<t*dt<<" "<<sqrt(core*h/M)<<" "<<sqrt(whole*h/M)<<" "<<sqrt(base*h/M);
 assert(!rev);
 double energy=0,amp[5]={},low[5]={};complex<double> phase[5]={},U[5],V[5];
 complex<double> roots[5];for(int j=0;j<5;j++)roots[j]=polar(1.,-2*M_PI*j/5);
 for(int k=1;k<=round(200/h);k++){
 double en=0;
 for(int c=0;c<M;c++){
 auto u=x[c];
 double d=((k==1?-u[k]:u[k-2])-u[k+2]+8*(u[k+1]-u[k-1]))/(12*h)-u[k]*ir[k];
 en+=.5*(d*d+v[c][k]*v[c][k])-.25*(u[k]+r[k])*g[c][k];
 }
 en*=4*M_PI*h/M;
 if(k==round(50/h)||k==round(100/h)||k==round(200/h))cout<<" "<<energy+en/3;
 energy+=en*((k%2)?4.:2.)/3;
 if(k>round(100/h))continue;
 complex<double> q[5]={},vel[5]={};
 for(int i=0;i<5;i++){
 for(int z=0;z<5;z++){
 U[z]=0;V[z]=0;
 for(int j=0;j<5;j++){int c=id(i,j,z);U[z]+=roots[((seed==2?2:1)*j)%5]*x[c][k];V[z]+=roots[((seed==2?2:1)*j)%5]*v[c][k];}
 }
 for(int l=0;l<5;l++){
 complex<double> a1=0,a2=0;for(int z=0;z<5;z++){a1+=U[z]*roots[l*z%5];a2+=V[z]*roots[l*z%5];}
 amp[l]+=norm(a1)+norm(a2)/.16;
 q[l]+=modes[l][i]*a1;vel[l]+=modes[l][i]*a2;
 }}
 for(int l=0;l<5;l++){
 low[l]+=norm(q[l])+norm(vel[l])/.16;
 phase[l]+=q[l]*(r[k]*exp(-r[k]/10));
 }}
 for(double d:amp)cout<<" "<<d;
 for(double d:low)cout<<" "<<d;
 for(auto d:phase)cout<<" "<<d.real()<<" "<<d.imag();
 cout<<endl;
 }
 for(int c=0;c<M;c++)for(int k=1;k<=n;k++){
 v[c][k]=v[c][k]*damp[k]+dt*.5*a[c][k];x[c][k]+=dt*v[c][k];}
 }
}
