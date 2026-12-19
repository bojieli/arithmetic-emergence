#include<dispatch/dispatch.h>
#include<cstdio>
#include<cstdlib>
#include<cmath>
#include<vector>
#include<algorithm>
#include<chrono>
using namespace std;
constexpr int G=125,N=440;
struct Tile {
 alignas(64) double A[G*N],B[G*N],D[G*N];
};
template<int lin>
inline void update(const double *__restrict a,double *__restrict b,const double *__restrict d,const int *ids,int j0,int j1,double dt2,bool first){
    for(int g=0;g<G;++g){
        auto p=a+g*N;
        auto w=b+g*N;
        auto k=d+g*N;
        auto x=a+N*ids[g*5+1],y=a+N*ids[g*5+2],z=a+N*ids[g*5+3],u=a+N*ids[g*5+4];
        for(int j=j0;j<j1;++j){
            double v=p[j];
            double step=k[j]*(p[j+1]-v)+k[j-1]*(p[j-1]-v);
            double f;
            if(lin)f=(4*v-x[j]-y[j]-z[j]-u[j])*.125;
            else f=(1+v)*.0625*(4*v*(2+v)-x[j]*(2+x[j])-y[j]*(2+y[j])-z[j]*(2+z[j])-u[j]*(2+u[j]));
            double acc=.25*step-dt2*f;
            w[j]=first?v+w[j]+.5*acc:2*v-w[j]+acc;
        }
    }
}
int main(int argc,char**argv){
    int hstep=atoi(argv[1]),T=atoi(argv[2]),lin=atoi(argv[3]),threads=atoi(argv[4]);
    int half;int ids[625];
    fread(&half,4,1,stdin);fread(ids,4,625,stdin);
    int n=2*half+1, stride=2*hstep, nt=50, S=N-2*nt, width=G*n;
    double dt=1./stride;
    vector<double> f(width*5);
    auto A=f.data(),B=A+width,D=B+width,A2=D+width,B2=A2+width;
    if(fread(A,8,3*width,stdin)!=3*width)return 2;
    for(int g=0;g<G;g++)for(int j:{0,n-1})A2[g*n+j]=B2[g*n+j]=A[g*n+j];
    vector<Tile> tmp(threads);
    auto tiles=tmp.data();
    auto start=chrono::steady_clock::now();
    for(int t=0;t<=stride*T;t+=nt){
        if(t%stride==0){
            for(int k:{-16,-8,-4,-2,-1,0,1,2,4,8,16}){
                for(int g=0;g<G;++g)fwrite(&A[g*n+half+hstep*k],8,1,stdout);
            }
            for(int q:{-1,1})for(int g=0;g<G;++g)fwrite(&A[g*n+half+q],8,1,stdout);
            if(t%(stride*20)==0)fprintf(stderr,"%d %.3f\n",t/stride,chrono::duration<double>(chrono::steady_clock::now()-start).count());
            fflush(stdout);
        }
        if(t==stride*T)break;
        int m0=t/nt;
        // exact discrete domain of dependence of recorded values through last step.
        int lo=max(1,half-(16*hstep+(T*stride-t-nt)));
        int hi=min(n-1,half+16*hstep+1+T*stride-t-nt);
        int nl=(hi-lo+S-1)/S;
        const int* id=ids;
        dispatch_apply(threads,dispatch_get_global_queue(QOS_CLASS_USER_INITIATED,0),^(size_t th){
            for(int s=th;s<nl;s+=threads){
                int j0=lo+s*S,j1=min(j0+S,hi);
                int off=j0-nt,len=j1-j0;
                int l=max(0,-off),r=min(N,n-off);
                auto a=tiles[th].A,b=tiles[th].B,d=tiles[th].D;
                for(int g=0;g<G;g++){
                    copy_n(A+g*n+off+l,r-l,a+g*N+l);
                    copy_n(B+g*n+off+l,r-l,b+g*N+l);
                    copy_n(D+g*n+off+l,r-l,d+g*N+l);
                    if(l>0)b[g*N+l]=a[g*N+l];
                    if(r<N)b[g*N+r-1]=a[g*N+r-1];
                }
                for(int k=0;k<nt;k++){
                    int il=max(l+1,k+1),ir=min(r-1,N-k-1);
                    if(lin)update<1>(a,b,d,id,il,ir,dt*dt,t+k==0);
                    else update<0>(a,b,d,id,il,ir,dt*dt,t+k==0);
                    swap(a,b);
                }
                for(int g=0;g<G;g++){
                    copy_n(a+g*N+nt,len,A2+g*n+j0);
                    copy_n(b+g*N+nt,len,B2+g*n+j0);
                }
            }
        });
        swap(A,A2);swap(B,B2);
    }
}
