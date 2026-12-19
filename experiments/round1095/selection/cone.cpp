#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <random>
#include <algorithm>

constexpr int M=125, N=4000, W=69;
int main(int argc,char**argv){
    if(argc<4)return 1;
    int seed=atoi(argv[1]),off=atoi(argv[2]),total=atoi(argv[3]);
    int ids[M][4];
    double D[2][M];
    if(fread(ids,sizeof(ids),1,stdin)!=1 || fread(D,sizeof(D),1,stdin)!=1)return 2;
    std::mt19937_64 rng(seed);
    std::normal_distribution<double> normal;
    std::uniform_int_distribution<int> mode(10,110);
    double u[M][W],old[M][W],coef[M][6][5];
    constexpr double scale=2*3.141592653589793/N;
    for(int r=0;r<total;r++){
        for(int q=0;q<M;q++){
            for(auto& p:coef[q]){
                p[0]=mode(rng);
                for(int h=1;h<5;h++)p[h]=normal(rng)*(h<3?.04:.16);
            }
            for(int i=0;i<W;i++){
                double x=0,v=0;
                for(auto& p:coef[q]){
                    const double phase=scale*p[0]*(N/2+off+i-34);
                    double c=cos(phase),s=sin(phase);
                    x+=c*p[1]+s*p[2];v+=c*p[3]+s*p[4];
                }
                u[q][i]=x;old[q][i]=v;
            }
        }
        if(!r)fwrite(coef,sizeof(coef),1,stdout);
        for(int j=0;j<=33;j++){
            if(j>=31){
                double x[3][M];
                for(int k=0;k<3;k++)for(int q=0;q<M;q++)x[k][q]=u[q][33+k];
                fwrite(x,sizeof(x),1,stdout);
            }
            if(j==33)break;
            for(int q=0;q<M;q++){
                const auto& a=u[q];
                for(int i=j+1;i<W-j-1;i++){
                    const double x=a[i];
                    double f=4*x*(2+x);
                    for(int k:ids[q]){
                        double y=u[k][i];f-=y*(2+y);
                    }
                    int p=(i+off)&1;
                    double acc=(D[p][q]*(a[i+1]-x)+D[1-p][q]*(a[i-1]-x))*2500.-(1+x)*f/16;
                    old[q][i]=j?2*x-old[q][i]+.0001*acc:x+.01*old[q][i]+.00005*acc;
                }
            }
            std::swap(u,old);
        }
    }
}
