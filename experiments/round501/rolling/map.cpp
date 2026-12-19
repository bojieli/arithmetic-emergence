#include<bits/stdc++.h>
using namespace std;
const int C=125,L=1605;
using row=double[L];row u[C],p[C],a[C],v[C],q[C],b[C],g[C],d[C];int nn[C][4],N;
double h,dt,pre[4][C][1601];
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
 ifstream in(argv[1],ios::binary);in.read((char*)pre,sizeof(pre));assert(in);
 h=atof(argv[2]);dt=atof(argv[3]);N=round(400/h);
 string mode=argv[4];double H=atof(argv[5]);bool tangent=H==0;
 for(int x=0;x<5;x++)for(int y=0;y<5;y++)for(int z=0;z<5;z++){
   int c=id(x,y,z),j=0;
   for(int k:{-1,1}){nn[c][j++]=id(x+k,y,z);nn[c][j++]=id(x,y+k,z+k*x);}
   for(int i=1;i<=N;i++){
     double r=i*h;int t=round(4*r);
     u[c][i]=r*pre[0][c][t];p[c][i]=r*pre[1][c][t];
   }
 }

 if(H!=0){
   // u=r(X-1); rX transforms as a scalar evaluated at t',r'
   double B=H/2, step=copysign(dt,H);
   row result[C],mom[C];
   int next=1;
   for(int tick=0;next*h<=320;tick++){
     force(false);
     if(tick)for(int c=0;c<C;c++)for(int i=1;i<N;i++)p[c][i]+=.5*step*a[c][i];
     while(next*h<=320){
       double r=next*h,D=1-B*B*r*r, tp=B*r*r/D,rp=r/D;
       if(abs(tp-tick*step)>.50001*dt)break;
       double tau=tp-tick*step;
       double T=(1+B*B*r*r)/(D*D),R=2*B*r/(D*D);
       int mid=round(rp/h);double y=rp/h-mid;
       for(int c=0;c<C;c++){
         double x=0,px=0,rx=0;
         for(int j=-3;j<=3;j++){
           double v=1,dv=0;
           for(int k=-3;k<=3;k++)if(k!=j){
             dv=(dv*(y-k)+v)/(j-k);v*=(y-k)/(j-k);
           }
           int idx=mid+j,i=abs(idx); double sign=idx>=0?1:-1;
           double val=sign*(u[c][i]+tau*(p[c][i]+.5*tau*a[c][i]));
           x+=v*val;rx+=dv*val/h;px+=v*sign*(p[c][i]+tau*a[c][i]);
         }
         result[c][next]=x+rp-r;
         mom[c][next]=T*px+R*(1+rx);
       }
       next++;
     }
     for(int c=0;c<C;c++)for(int i=1;i<N;i++){
        p[c][i]+=.5*step*a[c][i];u[c][i]+=step*p[c][i];
     }
   }
   for(int c=0;c<C;c++)for(int i=1;i<=N;i++){
      double r=i*h,D=1-B*B*r*r;
      u[c][i]=r<=320?result[c][i]:r*(1/D-1)+400*pre[0][c][1600];
      p[c][i]=r<=320?mom[c][i]:2*B*r/(D*D);
   }
 }
 tangent=false;
 for(int s=0;s<=round((tangent?360:300)/dt);s++){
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
