constexpr int LP=X*Y,HORIZON=26,CHANNELS=3,NC=6*34+CHANNELS*HORIZON*3;
struct Stamp{double a,r,i;};
__global__ void capture(const double*u,Stamp*d,bool pre){
 int i=blockIdx.x*256+threadIdx.x;if(i>=LP)return;
 int x=i/Y-X/2,y=i%Y-Y/2;
 if(pre){
  d[i]={sample(u[fold(CENTER+x)+m*fold(y)]),0,0};return;
 }
 int pos=site(x,y,0,0);
 double base=sample(u[pos]),a=0,r=0,s=0;
 for(int j=0;j<5;j++){
    double z=sample(u[pos+j])-base;
    a+=z;r+=z*C[10*j];s-=z*S[10*j];
 }
 d[i]={base+.2*a,.4*r,.4*s};
}
__global__ void trigger(const double*out,double*sensor,int*times){
 if(threadIdx.x||blockIdx.x)return;
 int A0=-1,B0=-1;
 for(int t=0;t<34;t++){
   const double*row=out+t*502;
   double wr=0,wi=0,checker=0,span=0,change=0;
   for(int p=0;p<100;p++){
     int x=p%10-5,y=p/10-5;
     double mn=row[5*p],mx=mn,avg=0,prev=0;
     for(int k=0;k<5;k++){
       double z=row[5*p+k];mn=fmin(mn,z);mx=fmax(mx,z);avg+=z;
       if(t>=8)prev+=row[5*p+k-8*502];
       wr+=(z-row[5*p])*C[10*k]*C[10*(y+5)%50];
       wi-=(z-row[5*p])*C[10*k]*S[10*(y+5)%50];
     }
     checker+=(x+y)%2?-avg:avg;
     span=fmax(span,mx-mn);if(t>=8)change=fmax(change,.2*fabs(avg-prev));
   }
   if(t>=8&&A0<0&&change>.01)A0=t;
   if(t>=8&&B0<0&&span>.0005)B0=t;
   sensor[6*t]=wr/500;sensor[6*t+1]=wi/500;sensor[6*t+2]=row[500]-row[501];
   sensor[6*t+3]=checker/500;sensor[6*t+4]=span;sensor[6*t+5]=change;
 }
 times[0]=A0;times[1]=B0;
}
__global__ void start(const Stamp*planes,Stamp*v,const int*times){
 int i=blockIdx.x*256+threadIdx.x;if(i>=LP)return;
 int x=i/Y-X/2,y=i%Y-Y/2,a=times[0],b=times[1];
 Stamp t=b<0?Stamp{0,0,0}:planes[LP*b+i];
 t.a=a<0?0:planes[LP*a+i].a-planes[LP*(a-8)+i].a;
 v[i]=t;
 v[LP+i]=(x>=-10&&x<10&&y>=-30&&y<30)?t:Stamp{0,0,0};
 bool comb=x>=-5&&x<5&&y%5==0&&y>=-25&&y<=20;
 v[2*LP+i]=(comb||(abs(x)<=2&&abs(y)<=1))?t:Stamp{0,0,0};
}
__global__ void power(const Stamp*v,Stamp*w){
 int i=blockIdx.x*256+threadIdx.x;if(i>=LP*CHANNELS)return;
 int x=i/Y%X,y=i%Y;
 double a=0,r=0,s=0;
 for(int j=1;j<=5;j+=4)for(int d=-j;d<=j;d+=2*j){
   Stamp p=v[i+Y*(periodic(x+d,X)-x)],q=v[i+periodic(y+d,Y)-y];
   int k=10*((x*d+5000)%5);
   double coef=j==1?.05:.2;
   a+=coef*(p.a+q.a);
   r+=coef*(p.r+q.r*C[k]-q.i*S[k]);
   s+=coef*(p.i+q.r*S[k]+q.i*C[k]);
 }
 w[i]={a,r,s};
}
__global__ void moments(const Stamp*v,double*out,int k){
 int b=threadIdx.x;if(b>=CHANNELS)return;
 v+=b*LP;
 double a=0,r=0,s=0;
 for(int c=-1;c<=1;c+=2)for(int x=-1;x<=1;x++)for(int y=-1;y<=1;y++)
    a-=c*(2-abs(x))*(2-abs(y))*v[(X/2+c+x)*Y+Y/2+y].a;
 for(int x=-5;x<5;x++)for(int j=-5;j<5;j++){
   double val=v[(X/2+x)*Y+Y/2+5*j].r;
   r+=val*C[10*(j+5)%50];s-=val*S[10*(j+5)%50];
 }
 out+=6*34+3*(b*HORIZON+k);
 out[0]=a/16;out[1]=r/200;out[2]=s/200;
}
