#include "../../round822/local/path.hpp"
Field B[N];
int main(){
 assert(fread(P,sizeof P,1,stdin)==1&&fread(idx,sizeof idx,1,stdin)==1&&fread(Z,sizeof Z,1,stdin)==1);
 for(int i=0;i<N;i++)for(int g=0;g<N;g++)B[i][g]=1/Z[i][g];
 L=N;build(6,false);
 for(int i=0;i<16;i++){
    int root;vector<int>w(L);
    assert(fread(&root,4,1,stdin)==1&&fread(w.data(),4,L,stdin)==size_t(L));
    State A(root,w);
    Field f[N],q[N],lo[N],hi[N],bank={},fresh={},umax={},mn={},mx={};
    double floor=0,minimum=1,ratio=1e100,sep=1e100;
    for(int l=0;l<N;l++){f[l]=B[A.pos[l]];floor+=1/A.u[l];}
    struct Move {int j,id;};
    vector<Move> candidates;
    for(int j=0;j<L;j++){
        int old=A.code(j);for(int id:groups[W[old].group])if(id!=old)candidates.push_back({j,id});
    }
    double need[N][N];
    double best=1e100,shortage=1e100;int at=0,bj=0,bid=0,now=0;
    auto price=[&](double &lower,double &factor){
        for(int l=0;l<N;l++){
            int p=A.pos[l];
            for(int t=0;t<N;t++)if(t!=p){
                double cost=0;
                for(int g=0;g<N;g++){
                    double d=B[t][g]-B[p][g];
                    cost+=d*(d>0?lo[l][g]:hi[l][g]);
                }
                cost/=N*N;
                need[l][t]=cost;lower=min(lower,cost-umax[l]);factor=min(factor,cost/umax[l]);
            }
        }
        if(now){
            for(auto m:candidates){
                int a=A.pos[m.j];double demand=0,gap=0;
                for(int offset=1;offset<6;offset++){
                    int t=P[W[m.id].offset[offset]][a],l=(m.j+offset)%L;
                    if(t==A.pos[l])continue;
                    demand=max(demand,need[l][t]/umax[l]);
                    gap+=max(0.,need[l][t]-umax[l]);
                }
                if(demand<best){best=demand;at=now;bj=m.j;bid=m.id;}
                shortage=min(shortage,gap);
            }
        }
    };
    int firstfail=0;
    for(int step=1;step<=40000;step++){
        for(int l=0;l<N;l++){
            int a=(l+N-1)%N,c=(l+1)%N,p=A.pos[l];
            double lost=0;
            for(int g=0;g<N;g++){
                double x=f[a][g]-f[l][g],y=f[c][g]-f[l][g],ds=.22*(x+y);
                q[l][g]=f[l][g]+B[p][g]*ds;
                lost+=.22*(x*x+y*y)-B[p][g]*ds*ds;
            }
            fresh[l]=bank[l]+lost/(N*N);
        }
        for(int l=0;l<N;l++){
            int p=A.pos[l];
            bank[l]=.25*(fresh[(l+1)%N]+fresh[(l+N-1)%N])+.5*fresh[l];
            umax[l]=max(umax[l],bank[l]);
            for(int g=0;g<N;g++){
                double v=f[l][g]=q[l][g],s=v*Z[p][g],y=s*s;
                lo[l][g]=step==1?y:min(lo[l][g],y);hi[l][g]=step==1?y:max(hi[l][g],y);
            }
        }
        if(step<=64||(!(step%8)&&step<=256)||(!(step%64)&&step<=2048)||!(step%1000)){
            now=step;price(sep,ratio);
            if(sep<=0&&!firstfail)firstfail=step;
            for(int l=0;l<N;l++){umax[l]=0;lo[l].fill(1e6);hi[l].fill(0);}
        }
    }
    printf("%d %d %d %d %.12g %.12g %.12g\n",i,at,bj,bid,best,shortage,ratio);fflush(stdout);
    continue;
    double e=0;
    mn.fill(1e6);
    for(int l=0;l<N;l++)for(int g=0;g<N;g++){
        double v=f[l][g];mn[g]=min(mn[g],v);mx[g]=max(mx[g],v);e+=v*v*Z[A.pos[l]][g];
    }
    e/=N*N;
    double capacity=*max_element(bank.begin(),bank.end())+max(0.,e-floor);
    for(int l=0;l<N;l++){
        int p=A.pos[l];umax[l]=capacity;
        for(int g=0;g<N;g++){double a=mn[g]*Z[p][g],b=mx[g]*Z[p][g];lo[l][g]=a*a;hi[l][g]=b*b;}
    }
    double late=1,lateq=1e100;price(late,lateq);
    for(int l=0;l<N;l++){
        int p=A.pos[l];umax[l]=(.9495-floor)/N;
        for(int g=0;g<N;g++){double a=N/A.u[g]*Z[p][g];lo[l][g]=hi[l][g]=a*a;}
    }
    double finalgap=1,finalq=1e100;price(finalgap,finalq);
    printf("%d %d %.12g %.12g %.12g %.12g %.12g %.12g %.12g %.12g\n",i,firstfail,sep,ratio,late,lateq,capacity,finalgap,finalq,finalgap+(.9495-floor)/N);fflush(stdout);
 }
}
