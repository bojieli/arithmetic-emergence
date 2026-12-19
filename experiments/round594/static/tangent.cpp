#include<bits/stdc++.h>
using namespace std;
constexpr int N=1204,M=125;
using row=double[N];
row x[M],v[M],a[M],b[M],g[M],dx1[M],dv[M],da[M],db[M],dg[M];
int nn[M][4];double pre[2][4002][M];
int id(int i,int j,int z){return ((i+5)%5*5+(j+5)%5)*5+(z+5)%5;}
int n;
row meanx[25],meanv[25],gz[25],dgz[25];
row r,ir,damp;
int main(int argc,char**argv){
 ifstream in(argv[1],ios::binary);in.read((char*)pre,sizeof(pre));assert(in);
 int w=atoi(argv[2]),seed=atoi(argv[3]); double dt=atof(argv[4]),h=atof(argv[5]),end=atof(argv[6]),edge=atof(argv[7]);
 double p=2*M_PI/5,tw=2-2*cos(w*p);
 mt19937 rng(seed);normal_distribution<double> norm;
 n=round((edge+200)/h);assert(n+2<N);
 for(int i=1;i<=n;i++){r[i]=h*i;ir[i]=1/r[i];damp[i]=exp(-dt*.25*pow(max(0.,(r[i]-edge)/200),3));}
 for(int i=0;i<5;i++)for(int j=0;j<5;j++)for(int z=0;z<5;z++){
 int c=id(i,j,z),idx=0;
 for(int l:{-1,1}){nn[c][idx++]=id(i+l,j,z);nn[c][idx++]=id(i,j+l,z+i*l);}
 double random1=norm(rng),random2=norm(rng);
 for(int k=1;k<=n;k++){
 int rr=round(4*r[k]);auto U=pre[0][rr];
 x[c][k]=r[k]*U[c];v[c][k]=r[k]*pre[1][rr][c];
 double A=0;for(int q=0;q<5;q++)A+=.4*cos(2*p*q)*U[c-z+q];
 dx1[c][k]=seed==0?r[k]*A*cos(p*j)*cos(2*p*z):random1*r[k]*exp(-.5*pow(r[k]/12,2));
 dv[c][k]=seed==0?0:.4*random2*r[k]*exp(-.5*pow(r[k]/12,2));
 }}
 if(seed==111){
 ifstream di("pert.bin",ios::binary);di.read((char*)pre,sizeof(pre));assert(di);
 for(int c=0;c<M;c++)for(int k=1;k<=n;k++){
 int rr=round(4*r[k]);dx1[c][k]=r[k]*pre[0][rr][c];dv[c][k]=r[k]*pre[1][rr][c];}}
 cout<<"t ydiff E50 E100 E200 tangent reduced odd_nl odd_tan\n";
 for(int t=0;t<=round(end/dt);t++){
 for(int c=0;c<M;c++)for(int i=1;i<=n;i++){
 b[c][i]=x[c][i]*(2+x[c][i]*ir[i]);
 db[c][i]=dx1[c][i]*(1+x[c][i]*ir[i]);}

 for(int c=0;c<25;c++)for(int k=1;k<=n;k++){
 double s=0,t=0;
 for(int z=0;z<5;z++){s+=b[5*c+z][k];t+=db[5*c+z][k];}
 meanx[c][k]=s/80;meanv[c][k]=t/40;}
 for(int c=0;c<25;c++){
 int q[8],j=0;
 for(int l:{1,-1,2,-2}){q[j++]=id(c/5+l,c%5,0)/5;q[j++]=id(c/5,c%5+l,0)/5;}
 for(int k=1;k<=n;k++){
 double s=0,t=0;for(int l=0;l<4;l++){s+=meanx[q[l]][k]-meanx[q[l+4]][k];t+=meanv[q[l]][k]-meanv[q[l+4]][k];}
 gz[c][k]=s;dgz[c][k]=t;}}
 for(int c=0;c<M;c++){auto d=nn[c];for(int i=1;i<=n;i++){
 double z=(4*b[c][i]-b[d[0]][i]-b[d[1]][i]-b[d[2]][i]-b[d[3]][i])/16;
 double dz=((4+tw)*db[c][i]-db[d[0]][i]-db[d[1]][i]-db[d[2]][i]-db[d[3]][i])/8;
 z+=gz[c/5][i];dz+=dgz[c/5][i];
 g[c][i]=-(1+x[c][i]*ir[i])*z;
 dg[c][i]=-(1+x[c][i]*ir[i])*dz-dx1[c][i]*ir[i]*z;}}
 auto kick=[&](row *x,row *v,row *a,row *g){
 for(int c=0;c<M;c++){
 auto u=x[c]; u[n+1]=u[n];u[n+2]=u[n-1];
 for(int k=1;k<=n;k++)a[c][k]=((k==1?u[k]:-u[k-2])+16*(u[k-1]+u[k+1])-30*u[k]-u[k+2])/(12*h*h)+g[c][k];
 if(t)for(int k=1;k<=n;k++)v[c][k]=(v[c][k]+dt*.5*a[c][k])*damp[k];
 }};
 kick(x,v,a,g);kick(dx1,dv,da,dg);
 if(t%int(round(20/dt))==0){
 double odd=0,dodd=0,core=0,dp=0,pp=0,mm=0;
 for(int c=0;c<M;c++){int d=c+(c/5%5==4?-20:5);int l=id(-(c/25),-(c/5%5),c%5);
 for(int k=1;k<=round(100/h);k++){
 odd+=pow(x[c][k]-x[l][k],2)+pow((v[c][k]-v[l][k])/.4,2); dodd+=pow(dx1[c][k]-dx1[l][k],2)+pow((dv[c][k]-dv[l][k])/.4,2);core+=pow(x[c][k]-x[d][k],2)+pow((v[c][k]-v[d][k])/.4,2);
 dp+=dx1[c][k]*v[c][k]+dv[c][k]*a[c][k]/.16;
 pp+=v[c][k]*v[c][k]+a[c][k]*a[c][k]/.16;
 mm+=dx1[c][k]*dx1[c][k]+dv[c][k]*dv[c][k]/.16;
 }}
 cout<<setprecision(13)<<t*dt<<" "<<sqrt(core*h/M);
 double energy=0;
 for(int k=1;k<=round(200/h);k++){
 double en=0;
 for(int c=0;c<M;c++){
 auto u=x[c];
 double d=((k==1?-u[1]:u[k-2])-u[k+2]+8*(u[k+1]-u[k-1]))/(12*h)-u[k]*ir[k];
 en+=.5*(d*d+v[c][k]*v[c][k])-.25*(u[k]+r[k])*g[c][k];}
 en*=4*M_PI*h/M;
 if(k==round(50/h)||k==round(100/h)||k==round(200/h))cout<<" "<<energy+en/3;
 energy+=en*((k%2)?4.:2.)/3;}
 cout<<" "<<sqrt(mm*h/M)<<" "<<sqrt(max(0.,mm-(w?0:dp*dp/pp))*h/M)<<" "<<.5*sqrt(odd*h/M)<<" "<<.5*sqrt(dodd*h/M)<<endl;}
 for(int c=0;c<M;c++)for(int k=1;k<=n;k++){
 v[c][k]=v[c][k]*damp[k]+dt*.5*a[c][k];x[c][k]+=dt*v[c][k];
 dv[c][k]=dv[c][k]*damp[k]+dt*.5*da[c][k];dx1[c][k]+=dt*dv[c][k];}
 }
}
