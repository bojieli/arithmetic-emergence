#include<bits/stdc++.h>
using namespace std;
const int C=625,L=808;
using row=double[L];row u[C],p[C],a[C],v[C],q[C],b[C],g[C],d[C];int nn[C][6],N;
double h,dt,pre[4][125][1601];
int id(int x,int y,int z){return ((x+5)%5*5+(y+5)%5)*5+(z+5)%5;}
void force(bool tangent){
 for(int c=0;c<C;c++)for(int i=1;i<N;i++){
   double x=u[c][i]/(i*h);
   g[c][i]=u[c][i]*(2+x);
   if(tangent)d[c][i]=2*(1+x)*v[c][i];
 }
 for(int c=0;c<C;c++){
   int *z=nn[c];
   for(int i=1;i<N;i++){
    auto lap=[&](row& y){return ((i==1?y[i]:-y[i-2])+16*(y[i-1]+y[i+1])-30*y[i]-y[i+2])/(12*h*h);};
    auto M=[&](row *y){return (6*y[c][i]-y[z[4]][i]-y[z[5]][i]-y[z[0]][i]-y[z[1]][i]-y[z[2]][i]-y[z[3]][i])/16;};
    double x=1+u[c][i]/(i*h);
    a[c][i]=lap(u[c])-x*M(g);
    if(tangent)b[c][i]=lap(v[c])-x*M(d)-v[c][i]/(i*h)*M(g);
   }
 }
}
int main(int argc,char**argv){
 ifstream in(argv[1],ios::binary);in.read((char*)pre,sizeof(pre));assert(in);
 h=atof(argv[2]);dt=atof(argv[3]);N=round(400/h);
 string mode=argv[4];double eps=atof(argv[5]);double H=atof(argv[7]);bool tangent=H==0;
 int l=atoi(argv[6]);assert(N+2<L);double k=2*M_PI/5;
 auto seed=[&](int c,int a,int t){
 int base=c%125;double D=0;
 for(int j=0;j<5;j++)D+=.4*cos(2*k*(base%5-j))*pre[a][base-base%5+j][t];
 return pre[a][base][t]+eps*cos(k*l*(c/125))*D;
 };
 for(int w=0;w<5;w++)
 for(int x=0;x<5;x++)for(int y=0;y<5;y++)for(int z=0;z<5;z++){
   int c=id(x,y,z)+125*w,j=0;
   for(int k:{-1,1}){nn[c][j++]=125*w+id(x+k,y,z);nn[c][j++]=125*w+id(x,y+k,z+k*x);nn[c][j++]=(c+625+125*k)%625;}
   for(int i=1;i<=N;i++){
     double r=i*h;int t=round(4*r);
     u[c][i]=r*seed(c,0,t);p[c][i]=r*seed(c,1,t);
   }
 }
 force(false);
 for(int c=0;c<C;c++)for(int i=1;i<=N;i++){
   double r=i*h;int t=round(4*r);
   v[c][i]=.5*r*r*p[c][i];
   q[c][i]=r+u[c][i]+r*r*seed(c,2,t)+.5*r*r*(mode=="harm"?r*seed(c,3,t):a[c][i]);
   if(mode=="tan"||mode=="bare"){v[c][i]=0;q[c][i]=(mode=="tan"?r+u[c][i]+r*r*seed(c,2,t):r);}
   u[c][i]+=H*v[c][i];p[c][i]+=H*q[c][i];
 }
 for(int s=0;s<=round(300/dt);s++){
    force(tangent);
    if(s)for(int c=0;c<C;c++)for(int i=1;i<N;i++){
        p[c][i]+=.5*dt*a[c][i];if(tangent)q[c][i]+=.5*dt*b[c][i];
    }
    if(s%int(round(.2/dt))==0){
      double out[4][C];
      for(int c=0;c<C;c++){
        auto center=[&](row &x){return (1.5*x[1]-.3*x[2]+x[3]/30.)/h;};
        out[0][c]=1+center(u[c]);out[1][c]=center(p[c]);out[2][c]=center(v[c]);out[3][c]=center(q[c]);
      }
      fwrite(out,sizeof(out),1,stdout);
    }
    for(int c=0;c<C;c++)for(int i=1;i<N;i++){
       p[c][i]+=.5*dt*a[c][i];u[c][i]+=dt*p[c][i];
       if(tangent){q[c][i]+=.5*dt*b[c][i];v[c][i]+=dt*q[c][i];}
    }
 }
}
