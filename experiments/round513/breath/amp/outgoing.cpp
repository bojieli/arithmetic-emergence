#include<bits/stdc++.h>
using namespace std;
const int C=125,L=1605;
using row=double[L];row u[C],p[C],a[C],v[C],q[C],b[C],g[C],d[C];int nn[C][4],N;
double h,dt,pre[4][C][3205];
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
    auto M=[&](row *y){return (4*y[c][i]-y[z[0]][i]-y[z[1]][i]-y[z[2]][i]-y[z[3]][i])/16;};
    double x=1+u[c][i]/(i*h);
    a[c][i]=lap(u[c])-x*M(g);
    if(tangent)b[c][i]=lap(v[c])-x*M(d)-v[c][i]/(i*h)*M(g);
   }
 }
}
int main(int argc,char**argv){
 ifstream in(argv[1],ios::binary);
 for(int j=0;j<4;j++)for(int c=0;c<C;c++){
   in.read((char*)pre[j][c],1601*sizeof(double));assert(in);
   for(int k=1601;k<3205;k++){
     if(j==0)pre[j][c][k]=pre[0][c][1600]*1600/k;
     if(j==2)pre[j][c][k]=-4*pre[0][c][k]/k;
   }
 }
 
 h=atof(argv[2]);dt=atof(argv[3]);N=round(atof(argv[6])/h);
 string mode=argv[4];double H=atof(argv[5]);bool tangent=H==0;
 for(int x=0;x<5;x++)for(int y=0;y<5;y++)for(int z=0;z<5;z++){
   int c=id(x,y,z),j=0;
   for(int k:{-1,1}){nn[c][j++]=id(x+k,y,z);nn[c][j++]=id(x,y+k,z+k*x);}
   for(int i=1;i<=N;i++){
     double r=i*h;int t=round(4*r);
     u[c][i]=r*pre[0][c][t];p[c][i]=r*pre[1][c][t];
   }
 }

 row D;
 for(int i=1;i<=N;i++){
   double r=i*h;
   D[i]=exp(-dt*.25*pow(max(0.,(r-(N*h-200))/200),3));
   int k=round(4*r);
   for(int c=0;c<C;c+=5){
     double av=0,bv=0;
     for(int j=0;j<5;j++){
      auto y=pre[1][c+j];
      double pr=(y[k-2]+8*(y[k+1]-y[k-1])-y[k+2])/3;
      v[c+j][i]=-1.5*u[c+j][i]-r*r*pre[2][c+j][k];
      q[c+j][i]=-1.5*p[c+j][i]-r*r*pr;
      av+=v[c+j][i]/5;
      bv+=q[c+j][i]/5;
     }
     for(int j=0;j<5;j++){
       v[c+j][i]-=av;q[c+j][i]-=bv;
       if(mode=="amp"){v[c+j][i]=u[c+j][i];q[c+j][i]=p[c+j][i];for(int n=0;n<5;n++){v[c+j][i]-=(u[c+n][i]-H*v[c+n][i]*(n<j))/5;q[c+j][i]-=(p[c+n][i]-H*q[c+n][i]*(n<j))/5;}}
       u[c+j][i]+=H*v[c+j][i];p[c+j][i]+=H*q[c+j][i];
     }
   }
 }
 for(int s=0;s<=round(atof(argv[7])/dt);s++){
    force(tangent);
    if(s){
      for(int c=0;c<C;c++)for(int i=1;i<N;i++){
        p[c][i]+=.5*dt*a[c][i];if(tangent)q[c][i]+=.5*dt*b[c][i];
      }
      auto damp=[&](row *Y){
          row m={};
          for(int c=0;c<C;c++)for(int i=N-int(200/h);i<N;i++)m[i]+=Y[c][i];
          for(int c=0;c<C;c++)for(int i=N-int(200/h);i<N;i++)Y[c][i]+=((D[i]*D[i])-1)*(Y[c][i]-m[i]/C);
      };
      damp(p);if(tangent)damp(q);
    }
    auto bc=[&](row *Y){
      double y0=0,y1=0,y2=0;
      for(int c=0;c<C;c++){
        y0+=Y[c][N]; y1+=Y[c][N-1]; y2+=Y[c][N-2];
        
      }
      double next=(y0-dt*(3*y0-4*y1+y2)/(2*h))/C;
      for(int c=0;c<C;c++){Y[c][N]=next;Y[c][N+1]=(3*y0-3*y1+y2)/C;}
    };
    if(s%int(round(1./dt))==0){
      double out[4][C];
      for(int c=0;c<C;c++){
        auto center=[&](row &x){return (1.5*x[1]-.3*x[2]+x[3]/30.)/h;};
        out[0][c]=1+center(u[c]);out[1][c]=center(p[c]);out[2][c]=center(v[c]);out[3][c]=center(q[c]);
      }
      fwrite(out,sizeof(out),1,stdout);
    }
    bc(u);if(tangent)bc(v);
    for(int c=0;c<C;c++)for(int i=1;i<N;i++){
       p[c][i]=p[c][i]+.5*dt*a[c][i];u[c][i]+=dt*p[c][i];
       if(tangent){q[c][i]=q[c][i]+.5*dt*b[c][i];v[c][i]+=dt*q[c][i];}
    }
 }
}
