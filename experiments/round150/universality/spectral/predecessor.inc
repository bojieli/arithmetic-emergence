__device__ double2 cadd2(double2 a,double2 b){return make_double2(a.x+b.x,a.y+b.y);}
__device__ double2 mul(double s,double2 a){return make_double2(s*a.x,s*a.y);}
__device__ double2 cmul(double2 a,double2 b){return make_double2(a.x*b.x-a.y*b.y,a.x*b.y+a.y*b.x);}
__global__ void envelope(double2*f,int center,double p){
 int k=blockIdx.x*BS+threadIdx.x;
 if(k>=V)return;
 int x=k%M,y=k/M%n,w=k/M/n,ww=wrap(w-center);
 double r=.04*sqrt(double(radius2(x,y,ww)));
 double amp=r>=3?0.:exp(-.5*r*r)*probe[x%5]*(r>2.5?.5+.5*cos(2*M_PI*(r-2.5)):1.);
 double s,c;sincos(.2*cent(ww)*p,&s,&c);
 f[k]=make_double2(amp*c,amp*s);
}
__global__ void clenshaw(const double2*f,const double2*v,double2*old,int t){
 int i=blockIdx.x*BS+threadIdx.x;
 if(i>=V)return;
 int x=i%M,y=i/M%n,w=i/M/n;
 double2 a=make_double2(co[x%5],si[x%5]),b=make_double2(a.x,-a.y);
 double2 u=cadd2(v[alongX(x+1,y,w)],v[alongX(x-1,y,w)]);
 u=cadd2(u,cadd2(cmul(a,v[i+M*(wrap(y+1)-y)]),cmul(b,v[i+M*(wrap(y-1)-y)])));
 u=cadd2(u,cadd2(v[i+M*n*(wrap(w+1)-w)],v[i+M*n*(wrap(w-1)-w)]));
 double2 l=cadd2(v[alongX(x+5,y,w)],v[alongX(x-5,y,w)]);
 l=cadd2(l,cadd2(v[i+M*(wrap(y+5)-y)],v[i+M*(wrap(y-5)-y)]));
 l=cadd2(l,cadd2(v[i+M*n*(wrap(w+5)-w)],v[i+M*n*(wrap(w-5)-w)]));
 double2 s=cadd2(mul(K,u),mul(W5,l));
 old[i]=cadd2(cadd2(mul((t?-2.:-1.)/span,s),mul(-1.,old[i])),cmul(coeff[t],f[i]));
}
__global__ void speedmoments(const double2*f,const double2*prev,double*part){
 int i=blockIdx.x*BS+threadIdx.x;
 double values[NC]={};
 if(i<V){
  int x=i%M,w=i/M/n;
  double2 a=f[i],b=prev[i];
  double weight=(x>0&&x<H?2.:1.);
  values[0]=weight*(b.y*a.x-b.x*a.y)/.2;
  for(int hop=1;hop<=5;hop+=4){
   double2 u=f[i+M*n*(wrap(w+hop)-w)];
   values[1]+=weight*.2*hop*(hop==1?K:W5)*(a.x*u.y-a.y*u.x);
  }
 }
 accumulate(values,part);
}
