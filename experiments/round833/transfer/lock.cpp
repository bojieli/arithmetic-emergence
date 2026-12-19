#include "../../round822/local/path.hpp"
Field B[N];
struct Medium: State{
 vector<Field> f,q;
 vector<double> bank;
 double heat=0,initial=0,spent=0,returned=0,diss=0,minstore=0,maxerr=0,maxstrain=0;
 long requested=0,broke=0,negotiated=0,stale=0;
 double eta;
 int radius;
 Medium(int root,const vector<int>&src,bool eq,double rate,int sites):State(root,src),f(L),q(L),bank(L,0),eta(rate),radius(sites){
    for(int i=0;i<L;i++)for(int g=0;g<N;g++){
        double x=eq?L/u[g]:B[pos[i]][g];
        f[i][g]=x;initial+=x*x*Z[pos[i]][g];
    }
    initial/=L*N;
 }
 void tick(int lock=-1){
    const double h=.22;
    double out=0;
    for(int i=0;i<L;i++){
        auto &a=f[i?i-1:L-1], &b=f[i], &c=f[i==L-1?0:i+1], &d=q[i], &m=B[pos[i]];
        double lost=0;
        int p=(i+L-lock)%L;
        bool left=lock>=0 && p<=5+1;
        bool right=lock>=0 && (p<=5||p==L-1);
        for(int g=0;g<N;g++){
            double x=left?0:a[g]-b[g],y=right?0:c[g]-b[g],ds=h*(x+y);
            d[g]=b[g]+m[g]*ds;
            lost+=h*(x*x+y*y)-m[g]*ds*ds;
        }
        lost/=L*N;
        assert(lost>=0);
        bank[i]+=eta*lost;out+=lost;
    }
    heat+=(1-eta)*out;diss+=out;f.swap(q);
 }
 void propose(int j,int id,int sensor){
    auto &r=W[id];int a=pos[j],nw[6];Field d={},F={};double cost=0,costs[6]={};
    assert(P[r.offset[k]][a]==pos[(j+k)%L]);
    for(int i=0;i<k;i++){
        int l=(j+i)%L,p=pos[l],t=P[r.offset[i]][a];nw[i]=t;
        for(int g=0;g<N;g++){
            d[g]+=Z[t][g]-Z[p][g];
            F[g]+=f[l][g];
            double y=f[l][g]*Z[p][g];
            costs[i]+=y*y*(B[t][g]-B[p][g]);cost+=y*y*(B[t][g]-B[p][g]);
        }
    }
    double actual=0,estimate=0;
    for(int g=0;g<N;g++){
        double y=F[g]/k,x=L/u[g];
        actual-=x*x*d[g]/(1+x*d[g]/L);
        estimate-=y*y*d[g]/(1+y*d[g]/L);
    }
    ++eligible;
    cost/=L*N;estimate/=L*N;actual/=L*N;
    // Snapshot the proposed window and put old balances in local packets.
    double old[6],packet[6],alloc[6],before=0;
    double now=0;
    for(int i=0;i<6;i++){
        int l=(j+i)%L;
        old[i]=packet[i]=bank[l];bank[l]=0;
        before+=old[i];costs[i]/=L*N;now+=max(0.,costs[i]);
    }
    for(int i=5;i>0;i--){
        tick();packet[i-1]+=packet[i];packet[i]=0;
    }
    bool wants=(sensor==0||estimate<-1.e-13);
    if(wants)requested++;
    bool funded=wants&&packet[0]>=now;
    if(funded)negotiated++;
    double spare=packet[0]-now;
    for(int i=0;i<6;i++){
        alloc[i]=funded&&before>0?max(0.,costs[i])+old[i]*(spare/before):old[i];
        if(i<5){
            assert(packet[i]+1e-13>=alloc[i]);
            packet[i+1]=max(0.,packet[i]-alloc[i]);packet[i]=0;
            tick();
        }else{
            assert(abs(alloc[i]-packet[i])<1.e-13);alloc[i]=packet[i];
        }
        bank[(j+i)%L]+=alloc[i];
    }
    // During veto exchange, the six sites are temporarily isolated.
    for(int t=0;t<10;t++)tick(j);
    if(!funded){if(wants)broke++;return;}
    // Requote from the live post-message field. A local failure vetoes the switch.
    bool feasible=true;
    for(int i=0;i<k;i++){
        int l=(j+i)%L,p=pos[l],t=nw[i];double value=0;
        for(int g=0;g<N;g++){
            double y=f[l][g]*Z[p][g];
            value+=y*y*(B[t][g]-B[p][g]);
        }
        costs[i]=value/(L*N);
        if(costs[i]>bank[l])feasible=false;
    }
    if(!feasible){broke++;stale++;return;}
    for(int i=0;i<k;i++){
        auto &cash=bank[(j+i)%L];double x=costs[i];
        if(x>0){spent+=x;cash-=x;}
        else {returned-=x;heat-=(1-eta)*x;cash-=eta*x;}
        assert(cash>=0);
    }
    ++accepted;increase+=(actual>1.e-13);
    for(int i=0;i<k;i++){
        int l=(j+i)%L,p=pos[l],t=nw[i];
        if(t!=p)for(int g=0;g<N;g++)f[l][g]*=Z[p][g]*B[t][g];
        pos[l]=t;w[l]=r.letter[i];
    }
    for(int g=0;g<N;g++)u[g]+=d[g];
 }
 void save(int seed,int eq,int sensor,int ticks,int sweep,int attempts){
    double K=0,e=0,cash=0;
    for(int i=0;i<L;i++){
        assert(pos[(i+1)%L]==idx[w[i]][pos[i]]);
        assert(bank[i]>=0);cash+=bank[i];
    }
    for(int g=0;g<N;g++){
        double sum=0,c=0;
        for(int i=0;i<L;i++){
            double v=f[i][g],z=Z[pos[i]][g];assert(v>0);
            sum+=v*z;e+=v*v*z;c+=z;
        }
        maxstrain=max(maxstrain,abs(sum/L-1));assert(abs(c-u[g])<1.e-7);K+=L/c;
    }
    K/=N;e/=L*N;
    maxerr=max({maxerr,abs(e+cash+heat-initial),abs(eta*(diss+returned)-spent-cash),abs(initial-e-diss+spent-returned)});
    assert(maxerr<1.e-10&&maxstrain<1.e-10&&e>=K-1.e-10&&heat>=0);
    printf("%ld %ld ",negotiated,stale);
    printf("%d %d %d %.4g %d %d %d %d %ld %ld %ld %ld %ld %.16g %.16g %.16g %.16g %.16g %.16g %.16g %.16g %.16g %.16g %.16g ",
       seed,eq,sensor,eta,ticks,radius,sweep,attempts,eligible,requested,broke,accepted,increase,initial,e,spent,returned,diss,cash,heat,maxerr,maxstrain,*min_element(bank.begin(),bank.end()),K);
    for(int i:pos)printf("%02x",i);printf("\n");
 }
};
int main(int argc,char**argv){
 assert(fread(P,sizeof P,1,stdin)==1&&fread(idx,sizeof idx,1,stdin)==1&&fread(Z,sizeof Z,1,stdin)==1);
 for(int i=0;i<N;i++)for(int g=0;g<N;g++)B[i][g]=1/Z[i][g];
 printf("negotiated stale seed eq sensor eta ticks window sweep attempts eligible requested broke accepted uphill initial E spent returned diss cash heat maxerr strain least K path\n");
 L=125;build(6,false);
 int count=atoi(argv[1]),n=atoi(argv[2]),width=atoi(argv[3]);
 for(int i=0;i<count;i++){
    int root;vector<int>w(L);
    assert(fread(&root,4,1,stdin)==1&&fread(w.data(),4,L,stdin)==size_t(L));
    for(int a=4;a<argc;a++)for(int sensor=0;sensor<2;sensor++){
        double rate=atof(argv[a]);int eq=rate<0;
        mt19937_64 rng(81900000+100*L+i);
        Medium A(root,w,eq,abs(rate),width);
        for(int it=0;it<=10*L;it++){
            if(!it||it==L||it==10*L)A.save(i,eq,sensor,n,it/L,it);
            if(it==10*L)break;
            if(!eq)for(int t=0;t<n;t++)A.tick();
            int j=uniform_int_distribution<int>(0,L-1)(rng),old=A.code(j);
            auto &opts=groups[W[old].group];double z=generate_canonical<double,53>(rng);
            int target=opts[min(int(z*opts.size()),int(opts.size())-1)];
            if(target!=old)A.propose(j,target,sensor);else {for(int t=0;t<10;t++)A.tick();for(int t=0;t<10;t++)A.tick(j);}
            if(eq)assert(A.accepted==0);
        }
    }
    fflush(stdout);
 }
}
