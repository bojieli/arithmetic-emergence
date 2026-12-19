#include<bits/stdc++.h>
using namespace std;
using vec=vector<double>;
int main(int argc,char**argv){
 ifstream in(argv[1],ios::binary);double hdr[4];in.read((char*)hdr,32);
 double w=hdr[0],m=hdr[1],n=hdr[3];
 vec y(n),u(n);in.read((char*)y.data(),n*8);in.read((char*)u.data(),n*8);
 double h=atof(argv[2]),dt=atof(argv[3]),v=atof(argv[4]),eps=atof(argv[5]);string kind=argv[6];
 double c0=(kind=="neutral"||kind=="common"?1+eps:1),cc=(kind=="charged"||kind=="common"?1+eps:1);
 double wt=kind=="width"?1+eps:1,yt=kind=="Y"?1+eps:1,k=kind=="gradient"?1+eps:1;
 if(kind=="mesh")h/=1+eps;
 const int T=atoi(argv[7]);double R=atof(argv[8]);
 int nr=ceil(R/h)+4,mid=ceil(R/h)+4,nz=8*((mid+int(ceil((R+v*T*.55)/h))+12)/8),N=nz*(nr+2);
 vec a(3*N),b(3*N);
 auto eval=[&](const vec &q,double r){double f=r*100;int l=f;if(l>=n-1)return q.back()*(n-1)/f;return q[l]+(f-l)*(q[l+1]-q[l]);};
 for(int i=0;i<nr;i++)for(int j=0;j<nz;j++){
  double z=h*(j-mid),r=hypot(i*h,z),Y=eval(y,r*yt),U=eval(u,r*wt);
  int p=(2+i)*nz+j;
  a[p]=Y;a[p+N]=U*cos(w*v*z*k);a[p+2*N]=U*sin(w*v*z*k);
  b[p]=0;b[p+N]=w*a[p+2*N];b[p+2*N]=-w*a[p+N];
 }
 double dh0=c0*c0*dt*dt/(12*h*h),dh1=cc*cc*dt*dt/(12*h*h),M=m*dt*dt;
 for(int step=0;step<=round(T/dt);step++){
  if(step%int(round(1/dt))==0){
   auto x=&a[2*nz+N],z=x+N;int pos=mid;double best=0,total=0,sum=0;
   auto norm=[&](int l){return x[l]*x[l]+z[l]*z[l];};
   for(int j=4;j<nz-4;j++){double q=norm(j);if(q>best){best=q;pos=j;}total+=q;sum+=q*j;}
   double l=norm(pos-1),r=norm(pos+1),peak=pos+.5*(l-r)/(l-2*best+r);
   for(double q:{peak,sum/total}){
    double re=0,im=0;int j=floor(q);
    for(int p=-4;p<=5;p++){
     double f=1;for(int t=-4;t<=5;t++)if(p!=t)f*=(q-j-t)/(p-t);
     re+=f*x[j+p];im+=f*z[j+p];
    }
    cout<<setprecision(16)<<(q-mid)*h<<" "<<re<<" "<<im<<" ";
   }
   cout<<"\n";
  }
  for(int j=0;j<3;j++){
   memcpy(&a[j*N+nz],&a[j*N+3*nz],nz*8);
   memcpy(&a[j*N],&a[j*N+4*nz],nz*8);
  }
  const double base=step?2:1,prev=step?-1:dt,f=step?1:.5;
  for(int i=0;i<nr-2;i++){
   double s=i?1./i:0.,rad=i?1:2;
   auto A=a.data()+(i+2)*nz,B=b.data()+(i+2)*nz;
   const double p1=rad*16+8*s,m1=rad*16-8*s,p2=-rad-s,m2=-rad+s,d0=-30-30*rad;
   #pragma omp simd
   for(int j=2;j<nz-2;j++){
    auto lap=[&](const double *q){return d0*q[0]+16*(q[-1]+q[1])-q[2]-q[-2]+p1*q[nz]+m1*q[-nz]+p2*q[2*nz]+m2*q[-2*nz];};
    double Y=A[j]+1,X=A[j+N],Z=A[j+2*N],V=M*Y*Y;
    B[j]=base*A[j]+prev*B[j]+f*(dh0*lap(A+j)-M*Y*(X*X+Z*Z));
    B[j+N]=base*X+prev*B[j+N]+f*(dh1*lap(A+j+N)-V*X);
    B[j+2*N]=base*Z+prev*B[j+2*N]+f*(dh1*lap(A+j+2*N)-V*Z);
   }
  }
  if(!step)for(int k=0;k<3;k++)for(int i=0;i<nr;i++)for(int j=0;j<nz;j++)if(i>=nr-2||j<2||j>=nz-2){int p=k*N+(2+i)*nz+j;b[p]=a[p];}
  a.swap(b);
 }
}
