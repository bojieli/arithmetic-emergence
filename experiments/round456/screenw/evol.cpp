#include <bits/stdc++.h>
using namespace std;
const int N=400, M=625; using row=double[N];
row x[M],v[M],xt[M],a[M],atx[M],sq[M],g0[M],f[M],s;
double Y[5][N],u[5][N],vol[N],T[5][5];int nb[M][6];
int id(int i,int j,int k,int z){return (((i+5)%5*5+(j+5)%5)*5+(k+5)%5)*5+(z+5)%5;}
void transform(row *x,row *y){
 for(int c=0;c<M;c+=5)for(int z=0;z<5;z++)for(int i=0;i<N;i++)
 y[c+z][i]=T[z][0]*x[c][i]+T[z][1]*x[c+1][i]+T[z][2]*x[c+2][i]+T[z][3]*x[c+3][i]+T[z][4]*x[c+4][i];
}
void force(row *x,row *y){
 for(int c=0;c<M;c++)for(int i=0;i<N;i++)sq[c][i]=x[c][i]*x[c][i];
 for(int c=0;c<M;c++){auto d=nb[c];for(int i=0;i<N;i++)
 y[c][i]=x[c][i]*(6*sq[c][i]-sq[d[0]][i]-sq[d[1]][i]-sq[d[2]][i]-sq[d[3]][i]-sq[d[4]][i]-sq[d[5]][i])/16;}
}
double h=.25,mu=.2536*sqrt(.1291940014);
int main(int argc,char**argv){
 string mode=argv[1];double w=atoi(argv[2])*.01,dt=atof(argv[3]),eps=atof(argv[4]);
 ifstream in(mode+argv[2]+".dat");
 for(int r=0;r<N;r++){in>>vol[r];for(auto &q:Y)in>>q[r];for(auto &q:u)in>>q[r];}assert(in);
 double p=2*M_PI/5;
 for(int z=0;z<5;z++)for(int q=0;q<5;q++)T[z][q]=(z==q)-.8*cos(p*(z-q));
 for(int i=0;i<5;i++)for(int j=0;j<5;j++)for(int k=0;k<5;k++)for(int z=0;z<5;z++){
 int c=id(i,j,k,z),n=0;
 for(int l:{-1,1}){nb[c][n++]=id(i+l,j,k,z);nb[c][n++]=id(i,j+l,k,z+i*l);nb[c][n++]=id(i,j,k+l,z);}
 for(int r=0;r<N;r++){
 double b=sqrt(2)*u[i][r];
 x[c][r]=Y[i][r]+b*(cos(2*p*z)*(1+eps*(cos(p*j)+cos(p*k)))+eps*cos(p*z));
 v[c][r]=w*b*sin(2*p*z);
 }}
 row left,right;
 for(int r=0;r<N;r++){left[r]=4*M_PI*r*r*h/vol[r];right[r]=4*M_PI*(r+1)*(r+1)*h/vol[r];}
 for(int it=0;it<=round(150/dt);it++){
 transform(x,xt);
 if(it%int(round(2/dt))==0){
 double dy=0,dw=0,odd=0,tot=0;
 for(int c=0;c<M;c++)for(int r=0;r<N;r++){
 int j=(c/25)%5,k=(c/5)%5;
 dy+=vol[r]*pow(x[c][r]-x[c+(j==4?-100:25)][r],2);
 dw+=vol[r]*pow(x[c][r]-x[c+(k==4?-20:5)][r],2);
 odd+=vol[r]*pow(x[c][r]-xt[c][r],2);
 tot+=vol[r]*pow(x[c][r]-1,2);
 }
 cout<<setprecision(13)<<it*dt<<" "<<sqrt(dy/M)<<" "<<sqrt(dw/M)<<" "<<sqrt(odd/M)<<" "<<sqrt(tot/M)<<endl;
 }
 force(x,a);force(xt,atx);transform(atx,f);
 fill(s,s+N,0.);
 for(int c=0;c<M;c++)for(int r=0;r<N;r++)s[r]+=x[c][r]*x[c][r];
 for(double &q:s){q/=M;q=mu*mu*(mode=="cw"?.5*q*log(q):1-1/sqrt(q));}
 double tau=it?dt:.5*dt;
 for(int c=0;c<M;c++){
 auto y=x[c];
 for(int r=0;r<N;r++)g0[c][r]=-(a[c][r]+f[c][r])*.5-s[r]*y[r];
 for(int r=1;r<N-1;r++)g0[c][r]+=left[r]*(y[r-1]-y[r])+right[r]*(y[r+1]-y[r]);
 g0[c][0]+=right[0]*(y[1]-y[0]);
 g0[c][N-1]+=left[N-1]*(y[N-2]-y[N-1])+2*right[N-1]*(1-y[N-1]);
 for(int r=0;r<N;r++){v[c][r]+=tau*g0[c][r];x[c][r]+=dt*v[c][r];}
 }
 }
}
