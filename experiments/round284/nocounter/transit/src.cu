__global__ void source(double*a,double*p,int phase,double re,double im){
 unsigned i=blockIdx.x*BS+threadIdx.x;if(i>=V)return;
 int x=i%M,y=center(i/M%n),w=center(i/M/n);
 double z=.05*sqrt(.3006716653840582)*envelope(sqrt(double(x*x+y*y+w*w))/(60*d));
 double q=2*M_PI*(y%5)/5+phase*M_PI/4;
 a[i]=z*cos(q);p[i]=z*(re*cos(q)-im*sin(q));
}
__global__ void inject(double*a,double*p,int phase,int sign){
 unsigned i=blockIdx.x*BS+threadIdx.x;if(i>=V)return;
 int w=i/M/n;
 double z=.0002*sign*envelope(fabs(double(center(wrap(w+100*d))))/(15*d));
 if(phase>=0){a[i]+=z;p[i]+=z;}else{a[i]=p[i]=z;}
}
