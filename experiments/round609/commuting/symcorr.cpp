#include<bits/stdc++.h>
using namespace std;
const int C=25,L=1605;
using row=double[L];row u[C],p[C],a[C],v[C],q[C],b[C],g[C],d[C];int nn[C][4],N;
double h,dt,pre[4][C][3205];
int id(int x,int y,int z){return ((x+5)%5)*5+(z+5)%5;}
void force(bool tangent,bool changed){
 for(int c=0;c<C;c++)for(int i=1;i<N;i++){
   double x=u[c][i]/(i*h);
   g[c][i]=u[c][i]*(2+x);
   if(tangent)d[c][i]=2*(1+x)*v[c][i];
 }

 if(changed){
   for(int c=0;c<C;c+=5)for(int i=1;i<N;i++){
     d[c][i]=0;
     for(int k=0;k<5;k++)d[c][i]+=g[c+k][i]*.2;
   }
   for(int x=0;x<5;x++)for(int y=0;y<1;y++){
     int c=id(x,y,0);
     int p[4]={id(x+1,y,0),id(x-1,y,0),id(x,y+1,0),id(x,y-1,0)};
     int q[4]={id(x+2,y,0),id(x-2,y,0),id(x,y+2,0),id(x,y-2,0)};
     for(int i=1;i<N;i++){
       b[c][i]=0;
       for(int k=0;k<4;k++)b[c][i]+=(d[p[k]][i]-d[q[k]][i])/16;
     }
   }
 }
 for(int c=0;c<C;c++){
   int *z=nn[c];
   for(int i=1;i<N;i++){
    auto lap=[&](row& y){return ((i==1?y[i]:-y[i-2])+16*(y[i-1]+y[i+1])-30*y[i]-y[i+2])/(12*h*h);};
    auto M=[&](row *y){return (4*y[c][i]-y[z[0]][i]-y[z[1]][i]-y[z[2]][i]-y[z[3]][i])/16;};
    double x=1+u[c][i]/(i*h);
    a[c][i]=lap(u[c])-x*(M(g)+(changed?b[c-c%5][i]:0));
    if(tangent)b[c][i]=lap(v[c])-x*M(d)-v[c][i]/(i*h)*M(g);
   }
 }
}
int main(int argc,char**argv){
 ifstream in(argv[1],ios::binary);
 for(int j=0;j<4;j++)for(int c=0;c<C;c++){
   in.read((char*)pre[j][c],1601*sizeof(double));assert(in);if(c%5==4)in.seekg(20*1601*sizeof(double),ios::cur);
   for(int k=1601;k<3205;k++){
     if(j==0)pre[j][c][k]=pre[0][c][1600]*1600/k;
     if(j==2)pre[j][c][k]=-4*pre[0][c][k]/k;
   }
 }
 
 h=atof(argv[2]);dt=atof(argv[3]);N=round(atof(argv[6])/h);
 string mode=argv[4];double H=atof(argv[5]);bool tangent=false;
 for(int x=0;x<5;x++)for(int y=0;y<1;y++)for(int z=0;z<5;z++){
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
 }
 if(H!=0)for(int i=1;i<=N;i++){
  double mean[125]={};
  for(int c=0;c<C;c++)mean[c-c%5]+=u[c][i]/5;
  for(int x=0;x<5;x++)for(int y=0;y<1;y++)for(int z=0;z<5;z++)
   {int c=id(x,y,z);u[c][i]+=H*(u[c][i]-mean[id(x,y,0)]);p[c][i]*=1-H;}
 }
 for(int s=0;s<=round(atof(argv[7])/dt);s++){
    force(false,false);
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
    if(s%int(round(2./dt))==0){
      double out[4][C];
      for(int c=0;c<C;c++){
        auto center=[&](row &x){return (1.5*x[1]-.3*x[2]+x[3]/30.)/h;};
        out[0][c]=1+center(u[c]);out[1][c]=center(p[c]);out[2][c]=center(v[c]);out[3][c]=center(q[c]);
      }
      static double re0[25],im0[25];double amp=0,x=0,y=0,l=0,m=0;
      for(int a=0;a<5;a++){
       double re=0,im=0;
       for(int z=0;z<5;z++){
        re+=out[0][5*a+z]*cos(4*M_PI*z/5)/5;
        im+=out[0][5*a+z]*sin(4*M_PI*z/5)/5;}
       if(s==0){re0[a]=re;im0[a]=im;}
       amp+=re*re+im*im;x+=re*re0[a]+im*im0[a];y+=im*re0[a]-re*im0[a];
       l+=re*re0[a]-im*im0[a];m+=im*re0[a]+re*im0[a];}
      double res[]={sqrt(amp),x,y,l,m};
      fwrite(res,sizeof(res),1,stdout);
    }
    bc(u);if(tangent)bc(v);
    for(int c=0;c<C;c++)for(int i=1;i<N;i++){
       p[c][i]=p[c][i]+.5*dt*a[c][i];u[c][i]+=dt*p[c][i];
       if(tangent){q[c][i]=q[c][i]+.5*dt*b[c][i];v[c][i]+=dt*q[c][i];}
    }
 }
}
