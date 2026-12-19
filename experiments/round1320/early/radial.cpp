#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <algorithm>
using namespace std;
constexpr int N=125;
struct Field { double u[N]; };
int main(int argc,char**argv){
 if(argc!=7)return 1;
 int T=atoi(argv[1]),mode=atoi(argv[3]),n=ceil(.975*T)+125;
 double dt=atof(argv[2]),alpha=atof(argv[4]),beta=atof(argv[5]),factor=atof(argv[6]);
 FILE *f=fopen("../../round1316/interference/carriers.txt","r");
 Field c[8][4];
 for(auto &pair:c)for(auto &v:pair)for(auto &z:v.u)if(fscanf(f,"%lf",&z)!=1)return 2;
 fclose(f);
 f=fopen("../../round1316/interference/params.txt","r");
 double m0,m1;if(fscanf(f,"%lf%lf",&m0,&m1)!=2)return 3;fclose(f);
 f=fopen("../../round1316/interference/profile.txt","r");
 vector<Field> a(n+1),p(n+1);
 int adj[4][N];
 for(int j=0;j<N;j++){
  int x=j/5%5,y=j/25,z=j%5;
  adj[0][j]=25*y+5*((x+1)%5)+z;
  adj[1][j]=25*y+5*((x+4)%5)+z;
  adj[2][j]=25*((y+1)%5)+5*x+(z+x)%5;
  adj[3][j]=25*((y+4)%5)+5*x+(z+5-x)%5;
 }
 for(int k=0;k<=8*n;k++){
  double r,U,A,B;if(fscanf(f,"%lf%lf%lf%lf",&r,&U,&A,&B)!=4)return 4;
  if(k%8)continue;
  for(int j=0;j<N;j++){
   double *u=&a[k/8].u[j],*v=&p[k/8].u[j];*u=-r*U;
   for(int l=0;l<2;l++){
    double t=l?beta:alpha,xx=c[mode][2*l].u[j],yy=c[mode][2*l+1].u[j],w=r*factor*(l?B:A);
    *u+=w*(cos(t)*xx-sin(t)*yy);
    *v+=w*(l?m1:m0)*(sin(t)*xx+cos(t)*yy);
   }
  }
 }
 fclose(f);
 auto drift=[&](double h){for(int r=1;r<n;r++)for(int j=0;j<N;j++)a[r].u[j]+=h*p[r].u[j];};
 auto kick=[&](double h){
  for(int r=1;r<n;r++){
   double q[N],ir=1./r;
   for(int j=0;j<N;j++){double u=a[r].u[j];q[j]=u*(2+u*ir);}
   for(int j=0;j<N;j++){
    double u=a[r].u[j];
    double g=q[adj[0][j]]+q[adj[1][j]]+q[adj[2][j]]+q[adj[3][j]]-4*q[j];
    p[r].u[j]+=h*(.95*(a[r-1].u[j]+a[r+1].u[j]-2*u)+(1+u*ir)*g/16);
   }
  }
 };
 double b=1/(2-cbrt(2.)),d=1-2*b;
 for(int k=0;k<=lround(T/abs(dt));k++){
  if(k%lround((T==1?.125:.5)/abs(dt))==0){
   if(T==1)fwrite(&a[10],sizeof(Field),1,stdout);
   else{fwrite(&a[1],sizeof(Field),1,stdout);fwrite(&a[100],sizeof(Field),1,stdout);}
  }
  if(k==lround(T/abs(dt)))break;
  drift(b*dt/2);kick(b*dt);drift((b+d)*dt/2);kick(d*dt);drift((b+d)*dt/2);kick(b*dt);drift(b*dt/2);
 }
}
