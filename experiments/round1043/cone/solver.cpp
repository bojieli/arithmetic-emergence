#include <cstdio>
#include <cstdlib>
#include <algorithm>
#include <cmath>
#include <vector>
using namespace std;
using V=vector<double>;
const int m=125;
int ids[m][5],n,N;
double t;
struct Pre {
    // cyclic, scaled Laplacian plus mass via rank-one correction; neutral via direct primitive.
    V C,D,Z,mean,chi;
    double a;
    Pre():C(n),D(n),Z(n),mean(n),chi(n){
        a=2.+t*.35/.65;
        for(int i=0;i<n;i++){
            double u=a+(i==0?1:0)+(i==n-1?1:0);
            C[i]=1./(u-(i?C[i-1]:0));
        }
        Z[0]=1;Z[n-1]=1;
        inv(Z.data());
        double den=1-Z[0]-Z[n-1];
        for(double &z:Z)z/=den;
    }
    void inv(double *p){
        p[0]*=C[0];
        for(int i=1;i<n;i++)p[i]=(p[i]+p[i-1])*C[i];
        for(int i=n-2;i>=0;i--)p[i]+=p[i+1]*C[i];
    }
    void solve(const V &r,V &out){
        fill(mean.begin(),mean.end(),0.);
        for(int k=0;k<m;k++)for(int i=0;i<n;i++)mean[i]+=r[k*n+i]/(m*.65);
        double flux=0,avg=0;
        for(int i=0;i<n;i++){flux-=mean[i];chi[i]=flux;avg+=flux;}
        double u=0,c=0;
        for(int i=0;i<n;i++){double p=chi[i]-avg/n;chi[i]=u;c+=u;u+=p;}
        for(double &z:chi)z-=c/n;
        for(int k=0;k<m;k++){
            double *p=out.data()+k*n;
            for(int i=0;i<n;i++)p[i]=r[k*n+i]/.65-mean[i];
            inv(p);double d=p[0]+p[n-1];
            for(int i=0;i<n;i++)p[i]+=d*Z[i]+chi[i];
        }
    }
};
double dot(const V &x,const V &y){double d=0;for(int i=0;i<N;i++)d+=x[i]*y[i];return d/N;}
void op(const V &x,const V &B,V &out){
    for(int k=0;k<m;k++){
        const double *u=x.data()+k*n,*b=B.data()+k*n;
        const double *q[5];for(int j=1;j<=4;j++)q[j]=x.data()+ids[k][j]*n;
        for(int i=0;i<n;i++){
            int l=i?i-1:n-1,r=i==n-1?0:i+1;
            out[k*n+i]=b[l]*(u[i]-u[l])+b[i]*(u[i]-u[r])+t/8*(4*u[i]-q[1][i]-q[2][i]-q[3][i]-q[4][i]);
        }
    }
}
int main(int argc,char **argv){
    n=atoi(argv[1]);N=n*m;
    if(fread(ids,4,m*5,stdin)!=m*5)return 1;
    V B(N),x(N),r(N),z(N),p(N),b(N);
    if(fread(B.data(),8,N,stdin)!=N)return 2;
    for(int k=0;k<m;k++)for(int i=0;i<n;i++)b[k*n+i]=B[k*n+i]-B[k*n+(i?i-1:n-1)];
    for(int arg=2;arg<argc;arg++){
        double h=atof(argv[arg]);t=h*h;Pre P;
        op(x,B,r);for(int i=0;i<N;i++)r[i]=b[i]-r[i];
        P.solve(r,p);double d=dot(r,p);
        int it=0;
        for(;it<130;it++){
            op(p,B,z);double a=d/dot(p,z);
            for(int i=0;i<N;i++){x[i]+=a*p[i];r[i]-=a*z[i];}
            P.solve(r,z);double e=dot(r,z);
            if(e<1.e-22)break;
            for(int i=0;i<N;i++)p[i]=z[i]+e/d*p[i];
            d=e;
        }
        for(int k=0;k<m;k++){
           double a=0;for(int i=0;i<n;i++)a+=x[k*n+i];
           for(int i=0;i<n;i++)x[k*n+i]-=a/n;
        }
        op(x,B,r);
        for(int i=0;i<N;i++)r[i]=b[i]-r[i];
        P.solve(r,z);
        double pen=0,ax=0,fl=0;
        for(int k=0;k<m;k++){
            auto u=x.data()+k*n;
            for(int i=0;i<n;i++){
                double v=1+u[i==n-1?0:i+1]-u[i];
                fl+=B[k*n+i]*v;ax+=B[k*n+i]*v*v;
            }
            for(int j=1;j<=4;j++){
                auto v=x.data()+ids[k][j]*n;
                for(int i=0;i<n;i++)pen+=(u[i]-v[i])*(u[i]-v[i]);
            }
        }
        printf("%.15g %d %.15g %.15g %.15g %.8g %.8g\n",h,it+1,fl/N,ax/N,pen*t/(16*N),sqrt(dot(r,r)),sqrt(abs(dot(r,z))));fflush(stdout);
    }
}
