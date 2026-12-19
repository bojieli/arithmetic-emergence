#define main previous
#include "../../round858/memory/foldbase.cpp"
#undef main
// R938 homogeneous, even in z. Fourth-order axial stencil replaces second-order fine grid.
int main(int argc,char **argv){
 int nr=atoi(argv[1]),nz=atoi(argv[2]);double dr=atof(argv[3]),dz=atof(argv[4]);dt=atof(argv[5]);
 L=nr*nz;
 if(fread(idx,4,N*5,stdin)!=N*5)return 1;
 V a(N*L),b(N*L);
 if(fread(a.data(),8,N*L,stdin)!=N*L||fread(b.data(),8,N*L,stdin)!=N*L)return 2;
 double hr=.5080384924246152/(12*dr*dr),hz=.5080384924246152/(12*dz*dz);
 int stride=round(1/dt);
 for(int n=0;n<=219*stride;n++){
    if(n%stride==0)for(int k=0;k<N;k++)fwrite(&a[k*L],8,1,stdout);
    // Shrink active rectangle with a margin for numerical dispersion.
    int mr=min(nr-2,1+int((40+.90*(219-n*dt))/dr));
    int mz=min(nz-2,1+int((40+.90*(219-n*dt))/dz));
    for(int k=0;k<N;k++)for(int i=0;i<mr;i++){
       const double *p=&a[k*L+i*nz];
       double *q=&b[k*L+i*nz];
       const double *A=&a[idx[k][1]*L+i*nz],*B=&a[idx[k][2]*L+i*nz],*C=&a[idx[k][3]*L+i*nz],*D=&a[idx[k][4]*L+i*nz];
       const double *u=&a[k*L+abs(i-1)*nz],*v=p+nz,*w=&a[k*L+abs(i-2)*nz],*y=p+2*nz;
       double m=i?1./i:0.;
       double r0=i?-30*hr:-60*hr,r1=i?(16-8*m)*hr:32*hr,r2=i?(16+8*m)*hr:32*hr,r3=i?(m-1)*hr:-2*hr,r4=i?(-1-m)*hr:-2*hr;
       auto step=[&](int j,int j1,int j2){
          double x=p[j];
          double f=4*x*(2+x)-A[j]*(2+A[j])-B[j]*(2+B[j])-C[j]*(2+C[j])-D[j]*(2+D[j]);
          double acc=r0*x+r1*u[j]+r2*v[j]+r3*w[j]+r4*y[j]+hz*(16*(p[j1]+p[j+1])-30*x-p[j2]-p[j+2])-(1+x)*f/16;
          q[j]=n?2*x-q[j]+dt*dt*acc:x+dt*(q[j]+.5*dt*acc);
       };
       step(0,1,2);step(1,0,1);
       for(int j=2;j<mz;j++)step(j,j-1,j-2);
    }
    a.swap(b);
 }
}
