#include <vector>
#include <cmath>
#include <cstdio>
#include <cstdlib>
using namespace std;
struct C{
 double a,b;
 C operator+(C z)const{return{a+z.a,b+z.b};}
 C operator-(C z)const{return{a-z.a,b-z.b};}
 C operator*(C z)const{return{a*z.a-b*z.b,a*z.b+b*z.a};}
 C operator*(double s)const{return{a*s,b*s};}
 double im(C z)const{return a*z.b-b*z.a;}
 double dot(C z)const{return a*z.a+b*z.b;}
 double norm()const{return dot(*this);}
};
int main(int argc,char**argv){
 int n=atoi(argv[1]),sub=atoi(argv[2]),pad=atoi(argv[3]),which=atoi(argv[4]);
 double v=.5,offset=atof(argv[5]);
 int X=(32+pad)*n/2,Y=(14+pad)*n/2,N=2*X+1,M=2*Y+1,p=3*n*n,m=sub*n*n;
 double dt=1./m,h=2./n,ds=h*h,a=.1,G=1/sqrt(1-v*v);
 int U=M*p;
 vector<C> x(N*U),old(N*U),next(N*U),carrier(p);
 for(int j=0;j<p;j++)carrier[j]={cos(2*M_PI*j/p),sin(2*M_PI*j/p)};
 for(int r:{0,1}){
    if(which!=2&&which!=r)continue;
    double u=r==0?v:-v,w=sqrt(1+3*a+pow(2*sin(M_PI*r/p)/ds,2));
    for(int i=1;i<N-1;i++)for(int k=1;k<M-1;k++){
      double d=(i-X)*h+(r==0?12:-12),b=(k-Y)*h+(r==0?-.5:.5)*offset,phi=-G*w*u*d,A=exp(-.5*a*(G*G*d*d+b*b));
      C f{A*cos(phi),A*sin(phi)},g=f*C{a*G*G*u*d,w*G};
      for(int j=0;j<p;j++){
        int l=i*U+k*p+j;C e=carrier[j*r];
        x[l]=x[l]+f*e;old[l]=old[l]+g*e;
      }
    }
 }
 auto lap=[&](int l,int j){
   return (x[l-p]+x[l+p]+x[l-U]+x[l+U]-x[l]*4)*(1/ds)+(x[l+(j==p-1?1-p:1)]+x[l+(j==0?p-1:-1)]-x[l]*2)*(1/(ds*ds));
 };
 auto force=[](double s){return 1.1-.1*log(max(s,1.e-100));};
 for(int i=1;i<N-1;i++)for(int l=i*U+p;l<(i+1)*U-p;l++){
   old[l]=x[l]-old[l]*dt+(lap(l,l%p)-x[l]*force(x[l].norm()))*(.5*dt*dt);
 }
 vector<C> c[2]={vector<C>(N*M),vector<C>(N*M)},vel[2]={vector<C>(N*M),vector<C>(N*M)};
 for(int t=0;t<=m*48;t++){
   for(int i=1;i<N-1;i++)for(int k=1;k<M-1;k++){
     int l=i*U+k*p;
     for(int j=0;j<p;j++,l++)
       next[l]=x[l]*2-old[l]+(lap(l,j)-x[l]*force(x[l].norm()))*(dt*dt);
   }
   if(t%m==0){
      double E=0,Q=0,I=0,Py=0,Px=0;double ir[2]={},qr[2]={},cr[2]={},yr[2]={},side[2]={},twt[2]={},py[2]={},px[2]={};
      for(int i=1;i<N-1;i++)for(int k=1;k<M-1;k++){
        C q[2]={},u[2]={};
        for(int j=0;j<p;j++){
          int l=i*U+k*p+j;C y=x[l],z=(next[l]-old[l])*(.5/dt);double S=y.norm();
          q[0]=q[0]+y;q[1]=q[1]+C{carrier[j].dot(y),carrier[j].im(y)};
          u[0]=u[0]+z;u[1]=u[1]+C{carrier[j].dot(z),carrier[j].im(z)};
          E+=.5*(z.norm()-y.dot(lap(l,j))+S*(force(S)+.1));
          Q+=y.im(z);I+=S;
          Py-=z.dot(x[l+p]-x[l-p])/(2*h);Px-=z.dot(x[l+U]-x[l-U])/(2*h);
        }
        for(int r=0;r<2;r++){
          c[r][i*M+k]=q[r]*(1./p);vel[r][i*M+k]=u[r]*(1./p);
          double wt=q[r].norm()/p,z=(i-X)*h;
          ir[r]+=wt;qr[r]+=q[r].im(u[r])/p;cr[r]+=z*wt;yr[r]+=(k-Y)*h*wt;
          if((r?-z:z)>0)side[r]+=wt;
        }
      }
      double unit=sqrt(M_PI/a)*h*h/p;
      printf("%.6g %.14g %.14g %.14g %.14g %.14g %.14g %.14g",t*dt,E*unit,Q*unit,I*unit,Px*unit,Py*unit,1-(ir[0]+ir[1])/I,(Q-qr[0]-qr[1])/Q);
      for(int r=0;r<2;r++){
         if(ir[r]/I<1e-10){printf(" 0 0 0 0 0 0 0 0 0 0");continue;}
         double cx=cr[r]/ir[r],cy=yr[r]/ir[r];
         for(int i=1;i<N-1;i++)for(int k=1;k<M-1;k++){
            int l=i*M+k;
            px[r]-=vel[r][l].dot(c[r][l+M]-c[r][l-M])*(.5*p/h);
            py[r]-=vel[r][l].dot(c[r][l+1]-c[r][l-1])*(.5*p/h);
            double xx=(i-X)*h-cx,yy=(k-Y)*h-cy;
            if(xx*xx+yy*yy<=36)twt[r]+=c[r][l].norm()*p;
         }
         auto cubic=[](C A,C B,C D,C F,double z){return B+((D-A)*.5+((A+D)*.5-B)*z+(F-D*3+B*3-A)*((z*z-1)/6))*z;};
         int i=floor(cx/h),k=floor(cy/h);
         double tx=cx/h-i,ty=cy/h-k;
         C samples[4];
         for(int ii=-1;ii<=2;ii++){int l=(i+X+ii)*M+k+Y;
            samples[ii+1]=cubic(c[r][l-1],c[r][l],c[r][l+1],c[r][l+2],ty);}
         C mid=cubic(samples[0],samples[1],samples[2],samples[3],tx);
         printf(" %.14g %.14g %.14g %.14g %.14g %.14g %.14g %.14g %.14g %.14g",ir[r]*unit,qr[r]*unit,cx,cy,px[r]*unit,py[r]*unit,atan2(mid.b,mid.a),sqrt(mid.norm()),side[r]/ir[r],twt[r]/ir[r]);
      }
      printf("\n");
   }
   old.swap(x);x.swap(next);
 }
}
