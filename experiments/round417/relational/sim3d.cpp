// R417: small CPU integrator for the invariant 25-component sector of the R404 continuum equations in 3D,
//   X_tt = Lap X - X M0(X^2 - 1)/2,   X = 1 + Q,   M0 = (4 - four neighbours)/8 as in round406/matter/matter.cpp.
// Centred Laplacian of order 4 (or 2 as a deliberately Lorentz-violating control), velocity Verlet, double precision.
// Exterior: outer two layers are set to the analytic field of uniformly moving 1/r' scalar tails; a sponge of width W
// damps the deviation of P from that exterior solution.  No GPU.
// usage: sim3d params.txt ic.bin out.bin
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
using namespace std;
const int B=25;
struct Src{double x,y,w,v,k;};
int main(int argc,char**argv){
 FILE*f=fopen(argv[1],"r");if(!f)return 1;
 int nx,ny,nw,order,nsrc,nl;double h,dt,T,tout,W,sig,ox,oy,ow;
 if(fscanf(f,"%d %d %d %lf %lf %lf %lf %d %lf %lf %lf %lf %lf",&nx,&ny,&nw,&h,&dt,&T,&tout,&order,&W,&sig,&ox,&oy,&ow)!=13)return 1;
 if(fscanf(f,"%d",&nsrc)!=1)return 1; vector<Src>src(nsrc);
 for(auto&s:src)if(fscanf(f,"%lf %lf %lf %lf %lf",&s.x,&s.y,&s.w,&s.v,&s.k)!=5)return 1;
 if(fscanf(f,"%d",&nl)!=1)return 1; vector<int>lx(nl),ly(nl);
 for(int i=0;i<nl;i++)if(fscanf(f,"%d %d",&lx[i],&ly[i])!=2)return 1;
 fclose(f);
 size_t n=size_t(nx)*ny*nw, L=n*B;
 vector<double>u(L),v(L),a(L,0.);
 f=fopen(argv[2],"rb");if(!f||fread(u.data(),8,L,f)!=L||fread(v.data(),8,L,f)!=L)return 2;fclose(f);
 FILE*out=fopen(argv[3],"wb");if(!out)return 3;
 int j1[B],j2[B],j3[B],j4[B];
 for(int x=0;x<5;x++)for(int z=0;z<5;z++){int j=5*x+z;j1[j]=(j+5)%25;j2[j]=(j+20)%25;j3[j]=x*5+(z+x)%5;j4[j]=x*5+(z+5-x)%5;}
 size_t sx=size_t(ny)*nw*B, sy=size_t(nw)*B, sw=B;
 // classify cells: 0 interior, 1 sponge, 2 fixed exterior
 vector<unsigned char>kind(n,0);vector<float>sg(n,0.f);
 for(int ix=0;ix<nx;ix++)for(int iy=0;iy<ny;iy++)for(int iw=0;iw<nw;iw++){
  int d=min(min(min(ix,nx-1-ix),min(iy,ny-1-iy)),min(iw,nw-1-iw));size_t c=(size_t(ix)*ny+iy)*nw+iw;
  if(d<2)kind[c]=2; else if(d*h<W){kind[c]=1;double s=(W-d*h)/W;sg[c]=sig*s*s;}
 }
 auto ext=[&](int ix,int iy,int iw,double t,double&q,double&p){
  q=0;p=0;double X=ox+ix*h,Y=oy+iy*h,Z=ow+iw*h;
  for(auto&s:src){double g2=1/(1-s.v*s.v),dw=Z-s.w-s.v*t,dx=X-s.x,dy=Y-s.y,r=sqrt(dx*dx+dy*dy+g2*dw*dw);
   q+=-s.k/r;p+=-s.k*s.v*g2*dw/(r*r*r);}
 };
 auto setext=[&](double t){
  for(int ix=0;ix<nx;ix++)for(int iy=0;iy<ny;iy++)for(int iw=0;iw<nw;iw++){
   size_t c=(size_t(ix)*ny+iy)*nw+iw;if(kind[c]!=2)continue;double q,p;ext(ix,iy,iw,t,q,p);
   for(int j=0;j<B;j++){u[c*B+j]=q;v[c*B+j]=p;}
  }
 };
 double c0,c1,c2;
 if(order==4){c0=-30./(12*h*h);c1=16./(12*h*h);c2=-1./(12*h*h);}else{c0=-2./(h*h);c1=1./(h*h);c2=0;}
 auto force=[&](){
  for(int ix=2;ix<nx-2;ix++)for(int iy=2;iy<ny-2;iy++)for(int iw=2;iw<nw-2;iw++){
   size_t k=((size_t(ix)*ny+iy)*nw+iw)*B;const double*p=u.data()+k;double q[B];
   for(int j=0;j<B;j++){double X=1+p[j];q[j]=X*X-1;}
   for(int j=0;j<B;j++){
    double lap=3*c0*p[j]+c1*(p[j+sx]+p[j-sx]+p[j+sy]+p[j-sy]+p[j+sw]+p[j-sw]);
    if(c2!=0)lap+=c2*(p[j+2*sx]+p[j-2*sx]+p[j+2*sy]+p[j-2*sy]+p[j+2*sw]+p[j-2*sw]);
    double g=(4*q[j]-q[j1[j]]-q[j2[j]]-q[j3[j]]-q[j4[j]])*.125;
    a[k+j]=lap-(1+p[j])*.5*g;
   }
  }
 };
 setext(0);force();
 long ns=lround(T/dt),every=lround(tout/dt);vector<float>buf(size_t(nw)*B*2);
 for(long s=0;s<=ns;s++){
  double t=s*dt;
  if(s%every==0){
   for(int l=0;l<nl;l++){
    size_t k=((size_t(lx[l])*ny+ly[l])*nw)*B;
    for(size_t i=0;i<size_t(nw)*B;i++){buf[i]=u[k+i];buf[size_t(nw)*B+i]=v[k+i];}
    fwrite(buf.data(),4,buf.size(),out);
   }
   fflush(out);
   if(s%(every*20)==0){double mx=0;for(size_t i=0;i<L;i+=7)mx=max(mx,fabs(u[i]));fprintf(stderr,"t %.2f max|Q| %.5f\n",t,mx);if(!(mx<10))return 5;}
  }
  for(size_t c=0;c<n;c++)if(kind[c]!=2){size_t k=c*B;for(int j=0;j<B;j++){v[k+j]+=.5*dt*a[k+j];u[k+j]+=dt*v[k+j];}}
  setext(t+dt);force();
  for(int ix=2;ix<nx-2;ix++)for(int iy=2;iy<ny-2;iy++)for(int iw=2;iw<nw-2;iw++){
   size_t c=(size_t(ix)*ny+iy)*nw+iw,k=c*B;
   for(int j=0;j<B;j++)v[k+j]+=.5*dt*a[k+j];
   if(kind[c]==1){double q,p;ext(ix,iy,iw,t+dt,q,p);double e=exp(-sg[c]*dt);for(int j=0;j<B;j++)v[k+j]=p+(v[k+j]-p)*e;}
  }
 }
 fclose(out);return 0;
}
