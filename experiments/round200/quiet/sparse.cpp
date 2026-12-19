#define main original
#include "audit.cpp"
#undef main
struct Fit{
 vec q[8];double r[8][8];
 double solve(vec const& y,vec* a,vec* da,int b,int d,coeff& x,double& step){
  int ix[]={0,1,8,9,2+2*b,3+2*b,10+2*d,11+2*d};
  vec z=y;double h[8];
  for(int i=0;i<8;i++){
   q[i]=a[ix[i]];
   for(int j=0;j<i;j++){
    r[j][i]=dot(q[i],q[j]);axpy(q[i],-r[j][i],q[j]);
   }
   r[i][i]=sqrt(dot(q[i],q[i]));
   for(int l=0;l<n;l++)q[i][l]/=r[i][i];
   h[i]=dot(z,q[i]);axpy(z,-h[i],q[i]);
  }
  double s=dot(z,z);if(!da)return s;
  x.fill(0.);vec v{};
  for(int i=7;i>=0;i--){
   for(int j=i+1;j<8;j++)h[i]-=r[i][j]*h[j];
   h[i]/=r[i][i];x[ix[i]]=h[i];axpy(v,h[i],da[ix[i]]);
  }
  for(int i=0;i<8;i++)axpy(v,-dot(v,q[i]),q[i]);
  step=dot(z,v)/max(1e-40,dot(v,v));
  return s;
 }
};
int phase(const coeff& x){
 if(min({x[0],x[1],x[8],x[9]})<=.2)return 5;
 double a[2]={},b[2]={};
 for(int i=0;i<2;i++)for(int k=2;k<=6;k+=2){
  a[i]+=x[8*i+k];b[i]+=x[8*i+k+1];
 }
 if(min(hypot(a[0],b[0]),hypot(a[1],b[1]))<=.2)return 5;
 double u=atan2(b[0],a[0])-atan2(b[1],a[1])+.181;
 int v=round(u*5/tau);
 return 2*abs(sin((u-v*tau/5)/2))<.09?(v+10)%5:5;
}
void solvefit(const double *row,FILE *out){
 int mask=row[0],id=row[1],c=row[2],t=row[3];
 double s=row[4];
 vec y{};
 for(int l=0;l<n;l++){
  int j=index1[l],samp=j/5;
  double v=raw[id][j];
  if(c>0&&c<=6)v+=eta[id][j]*pow(10.,c-12);
  if(c>=7){
   const double h[]={.0001,.001,.01,.05,.001,.01,.05};
   double delta=h[c-7]*(c>=11?1:eps[id][samp]);
   Interp interp(samp+5*delta,53);v=0;
   for(int k=0;k<4;k++)v+=interp.w[k]*raw[id][5*(interp.off+k)+j%5];
  }
  y[l]=v/scale;
 }
 Fit f;vec a[16],da[16];
 auto create=[&](double u){
  Interp p(16+100*u,33);
  for(int i=0;i<16;i++)for(int j=0;j<n;j++){
   int l=index1[j]+5*t;a[i][j]=p.apply(i,l);da[i][j]=p.apply(i,l,true);
  }
 };
 local.create(t,Interp(16+100*s,33),true);vec z=y;coeff full=local.solve(z);
 double best=1e100,step=0,shift=s;int b=0,d=0;coeff x{},grad{};
 create(s);
 for(int j=0;j<3;j++)for(int k=0;k<3;k++){
  double rss=f.solve(y,a,nullptr,j,k,x,step);
  if(rss<best){best=rss;b=j;d=k;}
 }
 for(int iter=0;iter<4;iter++){
  if(iter)create(shift);
  f.solve(y,a,da,b,d,x,step);
  if(iter<3)shift=clamp(shift+step,max(-.16,s-.01),min(.16,s+.01));
 }
 double vals[]={double(phase(full)),shift,magnitude(x,grad),double(phase(x)),double(b),double(d)};
 fwrite(vals,8,6,out);
}
int main(){
 FILE*f=fopen("bank.bin","rb");assert(fread(grid,sizeof(grid),1,f)==1);fclose(f);
 f=fopen("obs.bin","rb");assert(fread(raw,sizeof(raw),1,f)==1);fclose(f);
 for(auto &u:eta)for(auto&x:u)x=sqrt(-2*log(1-uni()))*cos(tau*uni());
 for(auto &u:eps)for(auto&x:u)x=2*uni()-1;
 f=fopen("output.bin","rb");auto out=fopen("sparse.bin","wb");
 double row[14];int prior=-1;
 while(fread(row,8,14,f)==14){
  int mask=row[0];if(prior!=mask){
   prior=mask;n=0;for(int j=0;j<265;j++)if(mask>>(j%5)&1)index1[n++]=j;
  }
  solvefit(row,out);
 }
 fclose(out);fclose(f);
}
