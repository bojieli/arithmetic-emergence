__device__ void harmonic(const double*u,int k,double&x,double&y){
 x=0.;y=0.;
 for(unsigned z=1;z<5;z++){
  double a=.2*(u[k+z*V]-u[k]);
  x+=a*co[z];y-=a*si[z];
 }
}
__device__ void accumulate(double*d,double*partial){
 __shared__ double tmp[NC][BS/32];
 int lane=threadIdx.x%32,warp=threadIdx.x/32;
 for(int c=0;c<NC;c++){
  double val=warpSum(d[c]);
  if(lane==0)tmp[c][warp]=val;
 }
 __syncthreads();
 if(!warp){
  for(int c=0;c<NC;c++){
   double val=warpSum(lane<BS/32?tmp[c][lane]:0.);
   if(!lane)partial[c*NB+blockIdx.x]=val;
  }
 }
}
__global__ void momentum(const double*q,const double*p,const double*prod,const double*src,double gamma,double*partial){
 int k=blockIdx.x*BS+threadIdx.x;
 double d[NC]={};
 if(k<V){
  int x=k%M,y=k/M%n,w=k/M/n;
  double mu=0.,pr=0.,pii=0.,fr=0.,fi=0.;
  double f0=src[k]-L<false>(src,x,y,w,0)/C;
  for(unsigned z=0;z<5;z++){
   double a=.2*p[k+z*V],b=.2*gamma*prod[k+z*V];
   double c=cos(2*M_PI*z/5),s=sin(2*M_PI*z/5);
   mu+=a;pr+=a*c;pii-=a*s;fr+=b*c;fi-=b*s;
  }
  double mr=0.;
  for(unsigned z=0;z<5;z++)mr+=.2*gamma*prod[k+z*V];
  for(int t=0;t<2;t++){
   int hop=t?5:1;
   int ia=k+M*n*(Wi(w+hop)-w),ib=k+M*n*(Wi(w-hop)-w);
   double u=0.,v=0.,dm=0.,dp=0.,df=0.;
   for(unsigned z=0;z<5;z++){
    double diff=.2*(q[ia+z*V]-q[ib+z*V])/(.4*hop);
    u+=diff*cos(2*M_PI*z/5);v-=diff*sin(2*M_PI*z/5);
    dm+=diff;dp+=diff*(p[k+z*V]-mu);df+=diff*(gamma*prod[k+z*V]-mr);
   }
   double p1=2*(pr*u+pii*v),f1=2*(fr*u+fi*v);
   double weight=(x>0&&x<H?2.:1.);
   d[6*t]=weight*mu*dm/.2;d[6*t+1]=weight*p1/.2;d[6*t+2]=weight*(dp-p1)/.2;
   d[6*t+3]=-.2*weight*f0*dm;d[6*t+4]=-.2*weight*f1;d[6*t+5]=-.2*weight*(df-f1);
  }
 }
 accumulate(d,partial);
}
__global__ void saveplus(const double*q,const double*p,const double*b,double*cache){
 unsigned k=blockIdx.x*BS+threadIdx.x;
 if(k<V){
  double ar,ai,pr,pii;
  harmonic(q,k,ar,ai);harmonic(p,k,pr,pii);
  cache[k]=ar;cache[k+V]=ai;cache[k+2u*V]=pr;cache[k+3u*V]=pii;cache[k+4u*V]=b[k];
 }
}
__device__ void odd(const double*q,const double*sq,const double*b,const double*cache,unsigned k,bool final,int mode,double&ar,double&ai,double&bi){
 double ur,ui;harmonic(q,k,ur,ui);
 if(final){
  ar=.5*(cache[k]-ur);ai=.5*(cache[k+V]-ui);bi=.5*(cache[k+4u*V]+b[k]);
 }else{
  ar=0.;ai=0.;bi=b[k];if(mode==1||mode==3)harmonic(sq,k,ar,ai);
  ar-=ur;ai-=ui;
 }
}
__global__ void readout(const double*q,const double*p,const double*sq,const double*sp,const double*b,const double*cache,double*partial,int center,int mode,double gamma,double momentum0,double speed,bool upper,bool final){
 int k=blockIdx.x*BS+threadIdx.x;
 double d[NC]={};
 if(k<V){
  int x=k%M,y=k/M%n,w=k/M/n;
  int pos=cent(wrap(w-center));
  double X=.2*pos/REF;
  double ar,ai,pr,pii,bi;
  odd(q,sq,b,cache,k,final,mode,ar,ai,bi);
  harmonic(p,k,pr,pii);
  if(final){pr=.5*(cache[k+2u*V]-pr);pii=.5*(cache[k+3u*V]-pii);}
  else{
   double a=0,b0=0;if(mode==1||mode==3)harmonic(sp,k,a,b0);
   pr=a-pr;pii=b0-pii;
  }
  double rho=-(pr*ai-pii*ar)/.2;
  d[0]=rho;d[1]=rho*X;d[3]=fabs(rho);d[4]=rho*bi;
  for(int t=0;t<6;t++){
   int len=t<2?1:t<4?4:5,hop=t%2?-len:len;
   int jj=Wi(w+hop),j=k+M*n*(jj-w);
   double br,bb,bj;
   odd(q,sq,b,cache,j,final,mode,br,bb,bj);
   double neutral=len==1?K:len==4?0.:W5;
   double bond=len==1?.8*K:len==4?.2*K:0.;
   d[2]+=.5*(neutral-gamma*bond*(bi+bj))*(ar*bb-ai*br)*.2*(cent(wrap(jj-center))-pos);
   if(len==5)d[5]+=.5*rho*bj*(hop>0?REF:-REF);
  }
  double u=X-(final?8*speed:0.);
  double r2=square(.2*cent(x)/REF)+square(.2*cent(y)/REF)+square(u);
  if(r2<225.){
   double weight=exp(-r2/50.)*probe[x%5]*(upper&&((x+y+w)&1)?-1.:1.);
   double sn,cs;sincos(momentum0*u,&sn,&cs);
   d[6]=weight*(ar*cs+ai*sn);d[7]=weight*(ai*cs-ar*sn);
  }else d[8]=fabs(rho);
  d[9]=ar*ar+ai*ai;
  for(int c=0;c<NC;c++)d[c]*=(x>0&&x<H?2:1)*(MIRROR&&(w==0||w==H)?.5:1.);
 }
 accumulate(d,partial);
}
