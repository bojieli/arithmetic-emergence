#define main previous
#include "../../round858/memory/foldbase.cpp"
#undef main
#include <algorithm>
#include <cassert>
struct Tape{
 V u,m;
 Tape():u(N*L),m(N*L){}
 void step(Row &r,int n){
   for(int j=0;j<N*L;j++)u[j]=r.f[j]*(2+r.f[j]);
   graph(u,m);
   for(int j=0;j<N*L;j++)u[j]=.5*(1+r.f[j])*m[j];
   r.step(u,n);
 }
};
struct Pull{
 V x,q,a,b,c,z;
 Pull():x(N*L),q(N*L),a(N*L),b(N*L),c(N*L),z(L){}
};
int main(){
    L=2429;dt=.0625;h=1;
    constexpr int T=2176, R=16, steps=T*R, block=192;
    const int M=steps+L*R+1,O=L*R;
    Row r;
    if(fread(idx,4,N*5,stdin)!=N*5)return 1;
    for(auto p:{&r.f,&r.v})if(fread(p->data(),8,N*L,stdin)!=N*L)return 2;
    V obs(2*N*(T+1));if(fread(obs.data(),8,obs.size(),stdin)!=obs.size())return 3;
    // transpose adjacency of folded graph
    vector<vector<int>> nb(N);
    for(int k=0;k<N;k++)for(int j=1;j<5;j++)nb[idx[k][j]].push_back(k);
    // each row's stencils sorted by j-i+2
    vector<V>D(5,V(L));
    for(int i=0;i<L-2;i++){
      if(i==0){D[2][0]=-7.5;D[3][0]=8.;D[4][0]=-.5;continue;}
      D[2][i]=-2.5;D[3][i]=4./3*(1.+1./i);D[4][i]=-(1.+2./i)/12.;
      D[1][i]=4./3*(1.-1./i);D[abs(i-2)-i+2][i]+=-(1.-2./i)/12.;
    }
    Tape tape;vector<Row> saved;
    for(int n=0;n<steps;n++){
        if(n%block==0)saved.push_back(r);
        tape.step(r,n);
    }
    V work(N*L),mass(N*L),base(N*L),G(N*L);
    Pull pulls[2];
    vector<V> K(2,V(M+O)),B(2,V(steps+1));
    vector<V> frames(block,V(N*L));
    for(int chunk=(steps-1)/block;chunk>=0;chunk--){
        int start=chunk*block,stop=min(start+block,steps);
        r=saved[chunk];
        for(int n=start;n<stop;n++){
            frames[n-start]=r.f;
            tape.step(r,n);
        }
        for(int n=stop-1;n>=start;n--){
            auto &F=frames[n-start];
            for(int i=0;i<N*L;i++)work[i]=F[i]*(2+F[i]);
            graph(work,mass);
            graph(F,base);
            for(int i=0;i<N*L;i++)G[i]=.5*mass[i]+(1.+F[i])*base[i];
            double fac=n?dt*dt:.5*dt*dt;
            for(int j=0;j<2;j++){
                auto &o=pulls[j];
                auto &x=o.x;auto &q=o.q;
                if((n+1)%R==0){
                    auto y=obs.data()+(j*(T+1)+(n+1)/R)*N;
                    for(int k=0;k<N;k++){x[k*L]+=y[k];B[j][n+1]+=y[k];}
                }
                fill(o.z.begin(),o.z.end(),0.);
                for(int k=0;k<N;k++){
                    int l=k*L;
                    auto X=&x[l],Q=&q[l];
                    for(int i=0;i<L-2;i++){
                        o.z[i]-=fac*G[l+i]*X[i];
                        o.a[l+i]=(1.+F[l+i])*X[i];
                        o.c[l+i]=(n?2.:1.)*X[i]+Q[i]+fac*(D[2][i]-.5*mass[l+i])*X[i];
                    }
                    for(int i=0;i<L-2;i++){
                        o.c[l+i+1]+=fac*D[3][i]*X[i];
                        o.c[l+i+2]+=fac*D[4][i]*X[i];
                    }
                    for(int i=2;i<L-2;i++){
                        o.c[l+i-1]+=fac*D[1][i]*X[i];
                        o.c[l+i-2]+=fac*D[0][i]*X[i];
                    }
                }
                // Boundary degrees held zero. Their adjoints never propagate.
                for(int k=0;k<N;k++){
                    int l=k*L;
                    for(int i=0;i<L-2;i++)o.b[l+i]=4*o.a[l+i];
                    for(int t:nb[k])for(int i=0;i<L-2;i++)o.b[l+i]-=o.a[t*L+i];
                    for(int i=0;i<L-2;i++){
                        q[l+i]=-x[l+i];x[l+i]=o.c[l+i]-.125*fac*(1.+F[l+i])*o.b[l+i];
                    }
                }
                B[j][n]+=o.z[0];
                for(int i=1;i<L-2;i++){
                    double z=o.z[i]/(2*i);
                    K[j][O+n+i*R]+=z;
                    K[j][O+n-i*R]-=z;
                }
            }
        }
    }
    for(int j=0;j<2;j++){
        fwrite(B[j].data(),8,B[j].size(),stdout);
        fwrite(K[j].data()+O,8,M,stdout);
    }
}
