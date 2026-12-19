#include<bits/stdc++.h>
using namespace std;
const int N=401;using row=double[N];
struct state{row x[25],p[25];};
struct coeff{row X[25],V[25];};
state d[2],old[2]; row amplitude[9][25],diag[25],mul[2][25],damp;
int nb[25][4];
int main(int argc,char**argv){
 int steps=atoi(argv[1]),y=atoi(argv[2]),w=atoi(argv[3]),skip=atoi(argv[4]);
 double om=.394591845,period=2*M_PI/om,dt=period/steps,theta=2*M_PI/5,cy=cos(y*theta),sy=sin(y*theta);
 ifstream in("bg.bin",ios::binary);in.read((char*)amplitude,sizeof(amplitude));assert(in);
 vector<coeff> C(steps);
 for(int c=0;c<25;c++){
 int i=c/5,z=c%5;
 nb[c][0]=(c+5)%25;nb[c][1]=(c+20)%25;nb[c][2]=i*5+(z+i)%5;nb[c][3]=i*5+(z+5-i)%5;
 for(int k=1;k<N;k++){
 damp[k]=exp(-dt*.25*pow(max(0.,(k-200.)/200),3));
 d[0].x[c][k]=k*amplitude[1][c][k];}}
 for(int t=0;t<steps;t++){
 auto &X=C[t].X;
 for(int c=0;c<25;c++)for(int k=1;k<N;k++){
 double v=amplitude[0][c][k];for(int l=1;l<=4;l++)if(l!=skip){
 double a=2*M_PI*l*t/steps;
 v+=cos(a)*amplitude[2*l-1][c][k]+sin(a)*amplitude[2*l][c][k];}
 X[c][k]=v;
 }
 for(int c=0;c<25;c++)for(int k=1;k<N;k++){
 double v=4*pow(X[c][k],2);for(int l:nb[c])v-=pow(X[l][k],2);
 C[t].V[c][k]=-v/16;
 }}
 cout<<"period lograte overlapRe overlapIm residual\n";
 for(int t=0;t<=steps*850;t++){
 if(t%steps==0){
 double a=0,u=0,b=0;
 for(int c=0;c<25;c++)for(int k=1;k<N;k++)for(int j=0;j<2;j++){
 double x=d[j].x[c][k],v=d[j].p[c][k];
 a+=x*x+v*v/.16;u+=x*old[j].x[c][k]+v*old[j].p[c][k]/.16;
 b+=(2*j-1)*(x*old[1-j].x[c][k]+v*old[1-j].p[c][k]/.16);}
 if(t)cout<<setprecision(12)<<t/steps<<" "<<log(a)*.5/period<<" "<<u/sqrt(a)<<" "<<b/sqrt(a)<<" "<<sqrt(max(0.,1-(u*u+b*b)/a))<<endl;
 for(auto &f:d)for(int c=0;c<25;c++)for(int k=1;k<N;k++){
 f.x[c][k]/=sqrt(a);f.p[c][k]/=sqrt(a);}
 memcpy(old,d,sizeof(d));}
 auto &B=C[t%steps];
 for(int j=0;j<2;j++)for(int c=0;c<25;c++)for(int k=1;k<N;k++)mul[j][c][k]=d[j].x[c][k]*B.X[c][k];
 for(int j=0;j<2;j++)for(int c=0;c<25;c++){
 auto x=d[j].x[c];auto v=d[j].p[c];auto m=mul[j];auto q=mul[1-j];auto l=nb[c];double s=sy*(j==0?-1:1);
 for(int k=1;k<N;k++){
 double a=k==1?-x[1]:x[k-2],b=x[min(k+1,N-1)],cc=x[min(k+2,N-1)];
 double lap=(-a-cc+16*(x[k-1]+b)-30*x[k])/12;
 double f=((6-2*cos(w*theta))*m[c][k]-m[l[0]][k]-m[l[1]][k]-cy*(m[l[2]][k]+m[l[3]][k])-s*(q[l[2]][k]-q[l[3]][k]))/8;
 v[k]=v[k]*damp[k]*damp[k]+dt*damp[k]*(lap+B.V[c][k]*x[k]-B.X[c][k]*f);
 }}
 for(auto &f:d)for(int c=0;c<25;c++)for(int k=1;k<N;k++)f.x[c][k]+=dt*f.p[c][k];
 }
}
