#include <bits/stdc++.h>
using namespace std;
const int N=LEN, M=25*SIDE*SIDE; using row=double[N];
row x[M],v[M],xt[M],a[M],atx[M],sq[M],g0[M],f[M],s;
double Y[5][N],u[5][N],vol[N],T[5][5];int nb[M][6];
int id(int i,int j,int k,int z){return (((i+5)%5*SIDE+(j+5)%SIDE)*SIDE+(k+5)%SIDE)*5+(z+5)%5;}
void transform(row *x,row *y){
 for(int c=0;c<M;c+=5)for(int z=0;z<5;z++)for(int i=0;i<N;i++)
 y[c+z][i]=T[z][0]*x[c][i]+T[z][1]*x[c+1][i]+T[z][2]*x[c+2][i]+T[z][3]*x[c+3][i]+T[z][4]*x[c+4][i];
}
void force(row *x,row *y){
 for(int c=0;c<M;c++)for(int i=0;i<N;i++)sq[c][i]=x[c][i]*x[c][i];
 for(int c=0;c<M;c++){auto d=nb[c];for(int i=0;i<N;i++)
 y[c][i]=x[c][i]*(6*sq[c][i]-sq[d[0]][i]-sq[d[1]][i]-sq[d[2]][i]-sq[d[3]][i]-sq[d[4]][i]-sq[d[5]][i])/16;}
}
double mu=.2536*sqrt(.1291940014),rot[5][5];
row damp,leftc,rightc;
int main(int argc,char**argv){
 string mode=argv[1]; bool rev=string(argv[2])=="rev",cw=mode=="cw";
 double h=atof(argv[3]),dt=atof(argv[4]),eps=atof(argv[5]),end=atof(argv[6]),edge=atof(argv[7]);
 ifstream in(mode+to_string(int(1/h))+".dat");
 for(int r=0;r<N;r++){
  if(r*h<200){for(auto &q:Y)in>>q[r];for(auto &q:u)in>>q[r];}
  else for(auto &q:Y)q[r]=1;
  vol[r]=4*M_PI*h*h*h*(r*r+r+1./3);
  leftc[r]=4*M_PI*r*r*h/vol[r];rightc[r]=4*M_PI*(r+1)*(r+1)*h/vol[r];
  damp[r]=exp(-dt*.25*pow(max(0.,((r+.5)*h-edge)/(N*h-edge)),3));
 }assert(in);
 double p=2*M_PI/5;
 for(int z=0;z<5;z++)for(int q=0;q<5;q++){
 T[z][q]=(z==q)-.8*cos(p*(z-q));
 rot[z][q]=(sin(p*(z-q))+2*sin(2*p*(z-q)))/5;}
 for(int i=0;i<5;i++)for(int j=0;j<SIDE;j++)for(int k=0;k<SIDE;k++)for(int z=0;z<5;z++){
 int c=id(i,j,k,z),n=0;
 for(int l:{-1,1}){nb[c][n++]=id(i+l,j,k,z);nb[c][n++]=id(i,j+l,k,z+i*l);nb[c][n++]=id(i,j,k+l,z);}
 for(int r=0;r<N;r++){
 double b=sqrt(2)*u[i][r];
 x[c][r]=Y[i][r]+b*(cos(2*p*z)*(1+eps*(cos(p*j)+cos(p*k)))+eps*cos(p*z));
 v[c][r]=.33*b*sin(2*p*z);
 }}
 double work=0;
 cout<<"t E25 E50 E100 E work Q dy dw odd\n";
 for(int it=0;it<=round(end/dt);it++){
 bool diag=it%int(round(2/dt))==0;
 if(rev||diag)transform(x,xt);
 force(x,a);
 if(rev){force(xt,atx);transform(atx,f);}
 fill(s,s+N,0.);
 for(int c=0;c<M;c++)for(int r=0;r<N;r++)s[r]+=x[c][r]*x[c][r];
 row W;
 for(int r=0;r<N;r++){
 double q=s[r]/M;W[r]=mu*mu*(cw?(q*q*(log(q)-.5)+.5)/8:.5*pow(sqrt(q)-1,2));
 s[r]=mu*mu*(cw?.5*q*log(q):1-1/sqrt(q));}
 double tau=it?dt*.5:0;
 for(int c=0;c<M;c++){
 auto y=x[c];
 for(int r=0;r<N;r++)g0[c][r]=-(rev?(a[c][r]+f[c][r])*.5:a[c][r])-s[r]*y[r];
 for(int r=1;r<N-1;r++)g0[c][r]+=leftc[r]*(y[r-1]-y[r])+rightc[r]*(y[r+1]-y[r]);
 g0[c][0]+=rightc[0]*(y[1]-y[0]);
 g0[c][N-1]+=leftc[N-1]*(y[N-2]-y[N-1])+2*rightc[N-1]*(1-y[N-1]);
 for(int r=0;r<N;r++)v[c][r]+=tau*g0[c][r];
 }
 auto damping=[&](){for(int c=0;c<M;c++)for(int r=int(edge/h);r<N;r++){
 double &v0=v[c][r]; work+=.5*vol[r]*(1-damp[r]*damp[r])*v0*v0/M;v0*=damp[r];}};
 if(it)damping();
 if(diag){
 double dy=0,dw=0,odd=0,Q=0;row e={};
 for(int c=0;c<M;c++){
 int j=(c/(5*SIDE))%SIDE,k=(c/5)%SIDE;
 for(int r=0;r<N;r++){
 double y=x[c][r],pot=(rev?.5*(a[c][r]+f[c][r]):a[c][r])*y*.25;
 e[r]+=vol[r]*(pot+.5*v[c][r]*v[c][r]);
 if(r+1<N){double de=.25*vol[r]*rightc[r]*pow(y-x[c][r+1],2);e[r]+=de;e[r+1]+=de;}
 else e[r]+=vol[r]*rightc[r]*pow(y-1,2);
 dy+=vol[r]*pow(y-x[c+(j+1==SIDE?1-SIDE:1)*5*SIDE][r],2);
 dw+=vol[r]*pow(y-x[c+(k+1==SIDE?1-SIDE:1)*5][r],2);
 odd+=vol[r]*pow(y-xt[c][r],2);
 double q=0;for(int l=0;l<5;l++)q+=rot[c%5][l]*x[c-c%5+l][r];
 Q+=vol[r]*v[c][r]*q;
 }}
 double E=0;cout<<setprecision(13)<<it*dt;
 for(int r=0;r<N;r++){E+=W[r]*vol[r]+e[r]/M;
 if((r+1)*h==25||(r+1)*h==50||(r+1)*h==100)cout<<" "<<E;}
 cout<<" "<<E<<" "<<work<<" "<<Q/M<<" "<<sqrt(dy/M)<<" "<<sqrt(dw/M)<<" "<<sqrt(odd/M)<<endl;
 }
 damping();
 for(int c=0;c<M;c++)for(int r=0;r<N;r++){v[c][r]+=.5*dt*g0[c][r];x[c][r]+=dt*v[c][r];}
 }
}
