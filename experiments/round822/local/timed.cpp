#include "path.hpp"
Field B[N];
struct Medium: State{
 vector<Field> f,q;
 long miss=0,bad=0,workup=0;
 double work=0,positive=0,err=0;
 Medium(int root,const vector<int>&src):State(root,src),f(L),q(L){
    for(int i=0;i<L;i++)f[i]=B[pos[i]];
 }
 void tick(){
    for(int i=0;i<L;i++){
        auto &a=f[i?i-1:L-1], &b=f[i], &c=f[i==L-1?0:i+1], &d=q[i], &m=B[pos[i]];
        for(int g=0;g<N;g++)
            d[g]=b[g]+.22*m[g]*((a[g]-b[g])+(c[g]-b[g]));
    }
    f.swap(q);
 }
 void proposal(int j,int id,int sensor){
    auto &r=W[id];int a=pos[j],nw[6];Field d={},F={};double delta=0;
    assert(P[r.offset[k]][a]==pos[(j+k)%L]);
    for(int i=0;i<k;i++){
        int l=(j+i)%L, p=pos[l], t=P[r.offset[i]][a];nw[i]=t;
        for(int g=0;g<N;g++){
            d[g]+=Z[t][g]-Z[p][g];
            if(sensor==5){if(i==0)F[g]=.5*(f[(j+L-1)%L][g]+f[(j+k)%L][g]);}else if(sensor!=1||i==3)F[g]+=f[l][g];
            double y=f[l][g]*Z[p][g];
            delta+=y*y*(B[t][g]-B[p][g]);
        }
    }
    double actual=0,estimate=0,rms=0;
    for(int g=0;g<N;g++){
        double y=F[g]/(sensor==1||sensor==5?1:k),x=L/u[g];
        actual-=x*x*d[g]/(1+x*d[g]/L);
        if(sensor==6||sensor==7)estimate+=y*y*d[g]*(-1+(sensor==6?2:4)*d[g]*y/L);
        else if(sensor==8)estimate+=y*y*d[g]*(-1+2.1025*d[g]/L);
        else estimate-=y*y*d[g]/(1+y*d[g]/L);
        rms+=(y/x-1)*(y/x-1);
    }
    ++eligible;err+=rms/N;
    delta/=L*N;estimate/=L*N;actual/=L*N;
    bool yes=(sensor==2?delta:estimate)<-1.e-13;
    if(sensor==9)yes=estimate< -1e-4;
    if(sensor==3)yes=true;
    if(sensor==4)yes=(actual<-1.e-13);
    if(!yes){miss+=(actual< -1.e-13);return;}
    ++accepted;increase+=(actual>1.e-13);bad+=(actual>=-1.e-13);
    workup+=(delta>1.e-13);work+=delta;positive+=max(delta,0.);
    for(int i=0;i<k;i++){
        int l=(j+i)%L,p=pos[l],t=nw[i];
        if(t!=p)for(int g=0;g<N;g++)f[l][g]*=Z[p][g]*B[t][g];
        pos[l]=t;w[l]=r.letter[i];
    }
    for(int g=0;g<N;g++)u[g]+=d[g];
 }
 void save(int seed,int sensor,int n,int it){
    double K=0,e=0,defect=0;
    for(int i=0;i<L;i++)assert(pos[(i+1)%L]==idx[w[i]][pos[i]]);
    for(int g=0;g<N;g++){
        double sum=0,c=0;
        for(int i=0;i<L;i++){
            double v=f[i][g],z=Z[pos[i]][g];
            assert(v>0);sum+=v*z;e+=v*v*z;c+=z;
        }
        defect=max(defect,abs(sum/L-1));assert(abs(c-u[g])<1.e-7);K+=L/c;
    }
    K/=N;e/=L*N;
    assert(defect<1.e-10 && e>=K-1e-10 && e<=.9495+work+1.e-10);
    printf("%d %d %d %d %ld %ld %ld %ld %ld %ld %.14g %.14g %.14g %.14g %.14g %.14g %.16g ",
        seed,sensor,n,it,eligible,accepted,increase,bad,miss,workup,work,positive,.9495+work-e,e,defect,sqrt(err/max(eligible,1L)),K);
    for(int i:pos)printf("%02x",i);printf("\n");
 }
};
int main(int argc,char**argv){
 assert(fread(P,sizeof P,1,stdin)==1&&fread(idx,sizeof idx,1,stdin)==1&&fread(Z,sizeof Z,1,stdin)==1);
 for(int i=0;i<N;i++)for(int g=0;g<N;g++)B[i][g]=1/Z[i][g];
 printf("attempts seed sensor ticks sweep eligible accepted increases bad missed workup work positive dissipated E defect rms K path\n");
 L=125;build(6,false);
 for(int i=0;i<atoi(argv[1]);i++){
    int root;vector<int>w(L);
    assert(fread(&root,4,1,stdin)==1&&fread(w.data(),4,L,stdin)==size_t(L));
    for(int a=3;a<argc;a++){
        int n=atoi(argv[a])%100000,sensor=atoi(argv[a])/100000;
        mt19937_64 rng(81900000+100*L+i);
        Medium A(root,w);
        int spent=0,cool=n,attempts=0;
        while(spent<80000&&attempts<1250){
            int m=min(80000-spent,cool);
            for(int t=0;t<m;t++)A.tick();
            spent+=m;
            if(m<cool)break;
            long before=A.accepted;
            attempts++;
            int j=uniform_int_distribution<int>(0,L-1)(rng),old=A.code(j);
            auto &opts=groups[W[old].group];double z=generate_canonical<double,53>(rng);
            int target=opts[min(int(z*opts.size()),int(opts.size())-1)];
            if(target!=old)A.proposal(j,target,sensor);
            cool=A.accepted>before?n:1;
        }
        while(spent<80000){A.tick();spent++;}
        printf("%d ",attempts);
        A.save(i,10,n,10);
    }
    fflush(stdout);
 }
}
