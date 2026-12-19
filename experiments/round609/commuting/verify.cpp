#include<bits/stdc++.h>
using namespace std;
const int C=25,L=810;
using row=double[L];
struct State {row x[C],p[C],a[C],b[C],g[C];};
State U,V,W;
double matrix[2][25][5][25];
double pre[4][125][1601];
int N;row ir,damp;
double h,dt;
void step(State &Y,bool kick,bool begin){
 for(int c=0;c<C;c++){
 auto x=Y.x[c],p=Y.p[c],a=Y.a[c];
 if(kick){
 x[N+1]=x[N];x[N+2]=x[N-1];
 for(int k=1;k<=N;k++)a[k]=((k==1?x[1]:-x[k-2])+16*(x[k-1]+x[k+1])-30*x[k]-x[k+2])/(12*h*h)+Y.g[c][k];
 if(!begin)for(int k=1;k<=N;k++)p[k]=(p[k]+dt*.5*a[k])*damp[k];}
 else for(int k=1;k<=N;k++){p[k]=p[k]*damp[k]+dt*.5*a[k];x[k]+=dt*p[k];}
 }}
int main(int argc,char**argv){
 ifstream f(argv[1],ios::binary);f.read((char*)pre,sizeof(pre));assert(f);
 ifstream z("C.bin",ios::binary);z.read((char*)matrix,sizeof(matrix));assert(z);
 int q=atoi(argv[2]),seed=atoi(argv[3]);
 h=atof(argv[4]);dt=atof(argv[5]);N=round(400/h);int T=round(atof(argv[6])/dt);
 mt19937 rng(seed);normal_distribution<double> dist;
 for(int i=1;i<=N;i++){
  ir[i]=1/(i*h);damp[i]=exp(-dt*.25*pow(max(0.,(i*h-200)/200),3));}
 for(int c=0;c<C;c++){
  double r1=dist(rng),r2=dist(rng);
  for(int i=1;i<=N;i++){
   double r=i*h;int l=round(r*4);
   U.x[c][i]=r*pre[0][c][l];U.p[c][i]=r*pre[1][c][l];
   double u=0;
   for(int a=0;a<5;a++)u+=r*.2*pre[0][c-c%5+a][l];
   V.x[c][i]=seed<=0?(U.x[c][i]-u)*cos((seed==-2?4:2)*M_PI*(c/5)/5):r*r1*exp(-r*r/288);
   V.p[c][i]=seed<=0?U.p[c][i]*cos((seed==-2?4:2)*M_PI*(c/5)/5):.4*r*r2*exp(-r*r/288);
  }}
 if(argc>8){
 double e=atof(argv[7]);
 for(int c=0;c<C;c++)for(int k=1;k<=N;k++){U.x[c][k]+=e*V.x[c][k];U.p[c][k]+=e*V.p[c][k];}}
 cout<<setprecision(12)<<"time E50 E100 E200 norm proj amplitude phase re0 im0 re1 im1 re2 im2\n";
 for(int t=0;t<=T;t++){
  for(int c=0;c<C;c++)for(int k=1;k<=N;k++){
   double y=U.x[c][k]*ir[k];
   U.b[c][k]=U.x[c][k]*(2+y);
   V.b[c][k]=V.x[c][k]*(1+y);
   W.b[c][k]=W.x[c][k]*(1+y);
   U.g[c][k]=V.g[c][k]=W.g[c][k]=0;
  }
  for(int c=0;c<C;c++){
   for(int j=0;j<C;j++){
    double a=matrix[0][c][0][j]*.5,b=matrix[0][c][q][j],e=matrix[1][c][q][j];
    if(abs(a)+abs(b)+abs(e)<1e-12)continue;
    if(!q)for(int k=1;k<=N;k++){U.g[c][k]+=a*U.b[j][k];V.g[c][k]+=b*V.b[j][k];}
    else for(int k=1;k<=N;k++){
     U.g[c][k]+=a*U.b[j][k];
     V.g[c][k]+=b*V.b[j][k]-e*W.b[j][k];
     W.g[c][k]+=b*W.b[j][k]+e*V.b[j][k];}}
   for(int k=1;k<=N;k++){
    double a=U.g[c][k]*ir[k],x=1+U.x[c][k]*ir[k];
    V.g[c][k]=-V.g[c][k]*x-a*V.x[c][k];
    W.g[c][k]=-W.g[c][k]*x-a*W.x[c][k];
    U.g[c][k]*=-x;}}
  step(U,true,!t);step(V,true,!t);if(q)step(W,true,!t);
  if(t%int(round(1/dt))==0){
   cout<<t*dt;double e=0,mm=0,dp=0,pp=0,va=0,vp=0;
   for(int k=1;k<=round(200/h);k++){
    double en=0;
    for(int c=0;c<C;c++){
     auto x=U.x[c];double p=U.p[c][k],a=U.a[c][k];
     double d=((k==1?-x[1]:x[k-2])-x[k+2]+8*(x[k+1]-x[k-1]))/(12*h)-x[k]*ir[k];
     en+=.5*(d*d+p*p)-.25*(x[k]+k*h)*U.g[c][k];
     if(k<=round(100/h)){
      mm+=pow(V.x[c][k],2)+pow(W.x[c][k],2)+(pow(V.p[c][k],2)+pow(W.p[c][k],2))/.16;
      dp+=V.x[c][k]*p+V.p[c][k]*a/.16;pp+=p*p+a*a/.16;
      double co=cos((seed==-2?4:2)*M_PI*(c/5)/5);
      va+=co*(V.x[c][k]*x[k]+V.p[c][k]*p/.16);
      vp+=co*(V.x[c][k]*p+V.p[c][k]*a/.16);}}
    en*=4*M_PI*h/C;
    if(k==round(50/h)||k==round(100/h)||k==round(200/h))cout<<" "<<e+en/3;
    e+=en*((k%2)?4.:2.)/3;}
   cout<<" "<<sqrt(mm*h/C)<<" "<<sqrt(max(0.,mm-(q?0:dp*dp/pp))*h/C)<<" "<<va*h/C<<" "<<vp*h/C;
   for(int y=0;y<=2;y++){
    double re=0,im=0;
    for(int z=0;z<5;z++){
     double x=U.x[5*y+z][1];
     re+=x*cos(4*M_PI*z/5);im+=x*sin(4*M_PI*z/5);}
    cout<<" "<<re<<" "<<im;}
   double re=0,im=0;
   for(int z=0;z<5;z++){
    double x=V.x[z][1];
    re+=x*cos(4*M_PI*z/5);im+=x*sin(4*M_PI*z/5);}
   cout<<" "<<re<<" "<<im<<endl;
   if(mm>1e36||!isfinite(mm))return 0;
  }
  step(U,false,false);step(V,false,false);if(q)step(W,false,false);
 }
}
