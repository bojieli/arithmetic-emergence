__global__ void nonlinear(const double*q,double*p,const double*lap,const double*S,const double*prod,const double*src,
                     double bg,double fp,double gamma){
 int k=blockIdx.x*BS+threadIdx.x;
 if(k>=V)return;
 int x=k%M,y=k/M%n,w=k/M/n;
 double u=(x+y+w)&1?-bg:bg;
 double g=gamma*(src[k]-L<false>(src,x,y,w,0)/C);
 double back[5],mb=0;
 #pragma unroll
 for(unsigned z=0;z<5;z++){
  back[z]=S[k]*lap[k+z*V]+L<true>(prod,x,y,w,z);
  mb+=back[z];
 }
 mb*=.2;
 #pragma unroll
 for(unsigned z=0;z<5;z++){
  unsigned i=k+z*V;
  double a=q[i],b=p[i];
  double rem=.2*((u+a)*log1p(a/u)-a);
  double next=2*a-b+.04*(-lap[i]+fp*a+rem+g+gamma*(back[z]-mb));
  if(!isfinite(next)||fabs(next)>2.||fabs(a)>2.||fabs(b)>2.){atomicExch(&bad,1);next=0.;}
  p[i]=next;
 }
}
__global__ void inject(const double*sq,const double*sp,double*q,double*p,int d,int mode,double amp,double re,double im){
 int k=blockIdx.x*BS+threadIdx.x;if(k>=V)return;
 int x=k%M,y=k/M%n,w=k/M/n;
 double r=.04*sqrt(double(radius2(x,y,wrap(w-d))));
 double env=r>=3?0.:exp(-.5*r*r)*amp*probe[x%5]*(r>2.5?.5+.5*cos(2*M_PI*(r-2.5)):1.);
 double a=0,b=0;
 for(unsigned z=0;z<5;z++){a+=sq[k+z*V];b+=sp[k+z*V];}
 a*=.2;b*=.2;
 for(unsigned z=0;z<5;z++){
  unsigned i=k+z*V;
  double f=mode==0?0.:mode==1?sq[i]:mode==2?a:sq[i]-a;
  double g=mode==0?0.:mode==1?sp[i]:mode==2?b:sp[i]-b;
  q[i]=f+env*co[z];
  p[i]=g+env*(re*co[z]-im*si[z]);
 }
}
__global__ void measure(const double*q,double*partial,int center){
 int k=blockIdx.x*BS+threadIdx.x;
 double d[NC]={};
 if(k<151*151*151){
  int x=k%151-75,y=k/151%151-75,w=k/(151*151)-75;
  int z2=x*x+y*y;
  if(z2+w*w<=75*75){
   int j=spatial(x,y,center+w);
   double a=0,b=0,m=0;
   for(unsigned z=0;z<5;z++){
    double v=q[j+z*V];
    a+=v*co[z];b-=v*si[z];m+=v;
   }
   d[0]=.04*(a*a+b*b);
   d[1]=d[0]*.2*w;
   for(int i=0;i<3;i++){
    int v=w-10*(i-1);
    if(z2+v*v<=25){
     double c=.2*probe[(x+1000)%5];
     d[2+3*i]=a*c;d[3+3*i]=b*c;d[4+3*i]=m*.2/515;
    }
   }
  }
 }
