__device__ double force(double x){return x*(.1*log(fmax(x*x,1e-100))-1);}
__global__ void paired(const double*u,double*p,const double*d,double*v,const double*drive,double scale,int q,int*guard){
 int i=blockIdx.x*256+threadIdx.x;if(i>=K)return;
 int w=i/D,y=i/5%n,x=i/(5*n)%n,z=i%5;
 double s=u[i],a=d[i],lu=0,ld=0;
 for(int r=-1;r<=1;r+=2){
  int inds[6]={5*n*(wrap(x+r)-x),5*(wrap(y+r)-y)+(z+2500+r*q*x)%5-z,D*(reflect(w+r)-w),
               5*n*(wrap(x+5*r)-x),5*(wrap(y+5*r)-y),D*(reflect(w+5*r)-w)};
  for(int j=0;j<6;j++){
    double k=j<3?.20890894205034952:1.;
    lu+=k*(u[i+inds[j]]-s);ld+=k*(d[i+inds[j]]-a);
  }
 }
 double F,G;
 if(fabs(s)>1e-48&&fabs(a)<=.5*fabs(s)){
    double r=a/s,H=.1*(log(s*s)+log1p(-r*r))-1,L=.1*log1p(2*r/(1-r));
    F=s*H+a*L;G=a*H+s*L;
 }else{
    atomicExch(guard,1);
    F=.5*(force(s+a)+force(s-a));G=.5*(force(s+a)-force(s-a));
 }
 p[i]=2*s-p[i]+h*h*(lu+F);
 v[i]=2*a-v[i]+h*h*(ld+G+scale*drive[i/5]);
}
struct Read{double center,response;};
__global__ void measure(const double*u,const double*d,Read*out){
 int w=threadIdx.x+30;if(w>90)return;
 double a=0,b=0;
 for(int z=0;z<5;z++){a+=u[w*D+z];b+=d[w*D+z];}
 out[w-30]={a/5,b/10};
}
