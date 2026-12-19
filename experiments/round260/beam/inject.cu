__global__ void inject(double*a,double*p,double2*u,double2*v,int mode,int sign,int offset){
 unsigned i=blockIdx.x*BS+threadIdx.x;if(i>=V)return;
 int w=center(wrap(i/M/n+100*d)),x=center(wrap(int(i%M)-5*d*offset)),y=center(i/M%n);
 double z=.0002*sign*cos(.2*w/d)*envelope(fabs(double(w))/(15*d))*envelope(sqrt(double(x*x+y*y))/(30*d));
 if(mode==1){a[i]+=z;p[i]+=z;}
 else{a[i]=p[i]=z;u[i]=v[i]=make_double2(0.,0.);}
}
