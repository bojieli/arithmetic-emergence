#include <gmpxx.h>
#include <mpfr.h>
#include <vector>
#include <iostream>
#include <cstdlib>
using F=mpf_class;
int main(int argc,char**argv){
 int n=atoi(argv[1]),j=atoi(argv[2]),bits=atoi(argv[3]),div=atoi(argv[4]),K=n/2;
 mpf_set_default_prec(bits);
 mpfr_t pi,angle,val;mpfr_inits2(bits+64,pi,angle,val,(mpfr_ptr)0);mpfr_const_pi(pi,MPFR_RNDN);
 std::vector<F> a(n),b(n),sq(n),sn(n),cs(n),W(K+1);
 F A=F(".009208151015845567")/(1<<j),m=sqrt((F(5)-sqrt(F(5)))/16);
 for(int k=0;k<n;k++){
  mpfr_mul_si(angle,pi,2*k,MPFR_RNDN);mpfr_div_si(angle,angle,n,MPFR_RNDN);
  mpfr_sin(val,angle,MPFR_RNDN);mpfr_get_f(sn[k].get_mpf_t(),val,MPFR_RNDN);
  mpfr_cos(val,angle,MPFR_RNDN);mpfr_get_f(cs[k].get_mpf_t(),val,MPFR_RNDN);
  a[k]=1+A*cs[k];b[k]=A*m*sn[k];
 }
 for(int l=1;l<=K;l++)for(int k=1;k<=K;k++)W[l]+=k*sn[k*l%n];
 F coeff=m*m/(4*(1-cs[1])*div*div),peak=0,J0,J,s,err;
 int when=0;
 for(int t=0;t<=100*div;t++){
  for(int i=0;i<n;i++)sq[i]=a[i]*a[i]-1;
  for(int i=0;i<n;i++){
   F z=coeff*a[i]*(2*sq[i]-sq[(i+1)%n]-sq[(i+n-1)%n]);
   if(!t)b[i]=a[i]+b[i]/div-z/2;
   else b[i]=2*a[i]-b[i]-z;
  }
  J=0;
  for(int l=1;l<=K;l++){
   s=0;for(int i=0;i<n;i++)s+=a[i]*(b[(i+l)%n]-b[(i+n-l)%n]);
   J+=W[l]*s;
  }
  if(t==0){J0=J;err=abs(4*J0*div/(A*A*m*n*n)-1);if(err>F("1e-50"))return 2;}
  err=abs((J-J0)/J0);if(err>peak){peak=err;when=t;}
  a.swap(b);
 }
 std::cout.precision(24);std::cout<<n<<" "<<j<<" "<<bits<<" "<<div<<" "<<peak<<" "<<when<<"\n";
}
