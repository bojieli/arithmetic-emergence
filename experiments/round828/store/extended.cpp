#include "../../round822/local/path.hpp"
Field B[N];
struct Medium: State{
 vector<Field> f,q;
 vector<double> bank;
 double heat=0,initial=0,spent=0,returned=0,diss=0,minstore=0,maxerr=0,maxstrain=0;
 long requested=0,broke=0;
 double eta,credit=0;
 int radius;
 Medium(int root,const vector<int>&src,bool eq,double rate,int sites):State(root,src),f(L),q(L),bank(L,0),eta(rate),radius(sites){
    for(int i=0;i<L;i++)for(int g=0;g<N;g++){
        double x=eq?L/u[g]:B[pos[i]][g];
        f[i][g]=x;initial+=x*x*Z[pos[i]][g];
    }
    initial/=L*N;
 }
 void tick(){
    const double h=.22;
    double out=0;
    for(int i=0;i<L;i++){
        auto &a=f[i?i-1:L-1], &b=f[i], &c=f[i==L-1?0:i+1], &d=q[i], &m=B[pos[i]];
        double lost=0;
        for(int g=0;g<N;g++){
            double x=a[g]-b[g],y=c[g]-b[g],ds=h*(x+y);
            d[g]=b[g]+m[g]*ds;
            lost+=h*(x*x+y*y)-m[g]*ds*ds;
        }
        lost/=L*N;
        assert(lost>=0);
        bank[i]+=eta*lost;out+=lost;
    }
    credit+=eta*out;heat+=(1-eta)*out;diss+=out;f.swap(q);
 }
 void propose(int j,int id,int sensor){
    auto &r=W[id];int a=pos[j],nw[6];Field d={},F={};double cost=0;
    assert(P[r.offset[k]][a]==pos[(j+k)%L]);
    for(int i=0;i<k;i++){
        int l=(j+i)%L,p=pos[l],t=P[r.offset[i]][a];nw[i]=t;
        for(int g=0;g<N;g++){
            d[g]+=Z[t][g]-Z[p][g];
            F[g]+=f[l][g];
            double y=f[l][g]*Z[p][g];
            cost+=y*y*(B[t][g]-B[p][g]);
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
    if(sensor==1&&estimate>=-1.e-13)return;
    if(sensor==2&&actual>=-1.e-13)return;
    requested++;
    int start=j+L-(radius-k)/2;
    double pot=0;
    for(int i=0;i<radius;i++)pot+=bank[(start+i)%L];
    if(cost>pot){broke++;return;}
    if(cost>0){
        double factor=1-cost/pot;
        assert(factor>=0);
        for(int i=0;i<radius;i++)bank[(start+i)%L]*=factor;
        spent+=cost;
    }else{
        for(int i=0;i<k;i++)bank[(j+i)%L]+=eta*(-cost)/k;
        heat-=(1-eta)*cost;returned-=cost;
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
    maxerr=max({maxerr,abs(e+cash+heat-initial),abs(credit+eta*returned-spent-cash),abs(initial-e-diss+spent-returned)});
    assert(maxerr<1.e-10&&maxstrain<1.e-10&&e>=K-1.e-10&&heat>=0);
    printf("%d %d %d %.4g %d %d %d %d %ld %ld %ld %ld %ld %.16g %.16g %.16g %.16g %.16g %.16g %.16g %.16g %.16g %.16g %.16g ",
       seed,eq,sensor,eta,ticks,radius,sweep,attempts,eligible,requested,broke,accepted,increase,initial,e,spent,returned,diss,cash,heat,maxerr,maxstrain,*min_element(bank.begin(),bank.end()),K);
    for(int i:pos)printf("%02x",i);printf("\n");
 }
};
int main(int argc,char**argv){
 assert(fread(P,sizeof P,1,stdin)==1&&fread(idx,sizeof idx,1,stdin)==1&&fread(Z,sizeof Z,1,stdin)==1);
 for(int i=0;i<N;i++)for(int g=0;g<N;g++)B[i][g]=1/Z[i][g];
 printf("seed eq sensor eta ticks window sweep attempts eligible requested broke accepted uphill initial E spent returned diss cash heat maxerr strain least K path\n");
 L=125;build(6,false);
 int count=atoi(argv[1]),n=atoi(argv[2]),width=atoi(argv[3]);
 for(int i=0;i<count;i++){
    int root;vector<int>w(L);
    assert(fread(&root,4,1,stdin)==1&&fread(w.data(),4,L,stdin)==size_t(L));
    for(int a=4;a<argc;a++)for(int sensor=0;sensor<2;sensor++){
        double rate=atof(argv[a]);int eq=rate<0;
        mt19937_64 rng(81900000+100*L+i);
        Medium A(root,w,eq,abs(rate),width);
        int ticks=0,wait=1024,it=0;
        A.save(i,eq,sensor,n,0,0);
        while(it<1250&&ticks<80000){
            int m=n==1024?min(80000-ticks,wait):16;
            for(int t=0;t<m;t++)A.tick();
            ticks+=m;
            if(n==1024&&m<wait)break;
            if(n==-16)A.eta=0;
            it++;
            auto before=A.accepted;
            int j=uniform_int_distribution<int>(0,L-1)(rng),old=A.code(j);
            auto &opts=groups[W[old].group];double z=generate_canonical<double,53>(rng);
            int target=opts[min(int(z*opts.size()),int(opts.size())-1)];
            if(target!=old)A.propose(j,target,sensor);
            wait=A.accepted>before?1024:1;
        }
        if(n==1024)while(ticks<80000){A.tick();ticks++;}
        if(n==-16)A.eta=abs(rate);
        A.save(i,eq,sensor,n,10,it);
    }
    fflush(stdout);
 }
}
