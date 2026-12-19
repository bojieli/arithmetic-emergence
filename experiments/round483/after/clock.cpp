#include<bits/stdc++.h>
using namespace std;
constexpr int N=1204,M=125;
using row=double[N];
row x[M],v[M],a[M],b[M],g[M],xt[M],ft[M],gg[M];
int nn[M][6];double T[5][5];double pre[2][4002][25];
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
 ifstream in(argv[1],ios::binary);in.read((char*)pre,sizeof(pre));assert(in);
 bool wy=string(argv[2])=="w",rev=string(argv[3])=="rev";
 double eps=atof(argv[4]),dt=atof(argv[5]),h=atof(argv[6]),end=atof(argv[7]),edge=atof(argv[8]);
 int seed=atoi(argv[9]);double p=2*M_PI/5;
 n=round((edge+200)/h);assert(n+2<N);
 for(int i=1;i<=n;i++){r[i]=h*i;ir[i]=1/r[i];damp[i]=exp(-dt*.25*pow(max(0.,(r[i]-edge)/200),3));}
 for(int z=0;z<5;z++)for(int q=0;q<5;q++)T[z][q]=(z==q)-.8*cos(p*(z-q));
 for(int i=0;i<5;i++)for(int j=0;j<5;j++)for(int z=0;z<5;z++){
 int c=id(i,j,z),idx=0;
 for(int l:{-1,1}){nn[c][idx++]=id(i+l,j,z);nn[c][idx++]=id(i,j+(wy?0:l),z+i*l);nn[c][idx++]=id(i,j+(wy?l:0),z);}
 for(int k=1;k<=n;k++){
 int rr=round(4*r[k]);auto U=pre[0][rr];
 double A=0;for(int q=0;q<5;q++)A+=.4*cos(2*p*q)*U[5*i+q];
 double delta=eps*A*cos((seed==2?2:1)*p*j);
 x[c][k]=r[k]*(U[i*5+z]+delta*(seed==1?sin(p*z+.7*i):cos(2*p*z)));
 v[c][k]=r[k]*pre[1][rr][i*5+z];
 }}
 
 for(int t=0;t<=round(end/dt);t++){
 force(x,g);
 if(rev){flip(x,xt);force(xt,ft);flip(ft,gg);}
 for(int c=0;c<M;c++){
 auto u=x[c]; u[n+1]=u[n];u[n+2]=u[n-1];
 for(int k=1;k<=n;k++)a[c][k]=((k==1?u[k]:-u[k-2])+16*(u[k-1]+u[k+1])-30*u[k]-u[k+2])/(12*h*h)+(rev?.5*(g[c][k]+gg[c][k]):g[c][k]);
 if(t)for(int k=1;k<=n;k++)v[c][k]=(v[c][k]+dt*.5*a[c][k])*damp[k];
 }
 if(t%int(round(2/dt))==0){
 double core=0,whole=0,base=0;
 for(int c=0;c<M;c++){int d=c+(c/5%5==4?-20:5);
 for(int k=1;k<=n;k++){
 double amp=pow(x[c][k]-x[d][k],2)+pow((v[c][k]-v[d][k])/.4,2);
 if(r[k]<=100){core+=amp;base+=pow(x[c][k],2);}
 whole+=amp;
 }}

 static double re[25][5],im[25][5];
 if(!t)for(int i=0;i<25;i++)for(int z=0;z<5;z++){re[i][z]=cos(2*p*z);im[i][z]=sin(2*p*z);}
 double out[103]={t*dt,sqrt(core*h/M),sqrt(whole*h/M)};
 for(int i=0;i<25;i++)for(int k=1;k<=lround(20/h);k++)for(int z=0;z<5;z++){
   double w=x[i*5+z][k];
   if(k==1){out[3+2*i]+=w*re[i][z];out[4+2*i]+=w*im[i][z];}
   out[53+2*i]+=w*r[k]*re[i][z];out[54+2*i]+=w*r[k]*im[i][z];
 }
 fwrite(out,8,103,stdout);
 if(!(t%lround(100/dt)))fflush(stdout);
 }
  for(int c=0;c<M;c++)for(int k=1;k<=n;k++){
 v[c][k]=v[c][k]*damp[k]+dt*.5*a[c][k];x[c][k]+=dt*v[c][k];}
 }
}
