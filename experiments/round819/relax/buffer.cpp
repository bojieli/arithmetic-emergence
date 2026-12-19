#include <array>
#include <cstdio>
#include <cmath>
#include <random>
#include <cassert>
#include <map>
#include <vector>
#include <algorithm>
using namespace std;
constexpr int N=125;
int P[N][N],idx[4][N];
using Field=array<double,N>;
Field Z[N];
int L,buffer;
struct Word{
 int letter[6],offset[7]={},group;
};
vector<Word> W;
vector<vector<int>> groups;
int k;
void build(int a,bool counts){
 k=a;
 W.assign(1<<(2*k),Word{});
 groups.clear();
 map<int,int> key;
 for(int w=0;w<int(W.size());w++){
    Word &r=W[w];int hash=0;
    for(int j=0;j<k;j++){
        int s=(w>>(2*j))&3;r.letter[j]=s;r.offset[j+1]=idx[s][r.offset[j]];
        hash+=1<<(3*s);
    }
    int id=(counts?N*hash:0)+r.offset[k];
    if(!key.count(id)){key[id]=int(groups.size());groups.emplace_back();}
    r.group=key.at(id);groups[r.group].push_back(w);
 }
}
struct State{
 vector<int> pos,w;
 Field u={};
 long missed=0,accepted=0,eligible=0,increase=0;
 State(int root,const vector<int>& src):pos(L),w(src){
    int a=root;
    for(int i=0;i<L;i++){
        pos[i]=a; a=idx[w[i]][a];
        for(int g=0;g<N;g++)u[g]+=Z[pos[i]][g];
    }
    assert(root==a);
 }
 int code(int j)const{
    int x=0;
    for(int i=0;i<k;i++) x+=w[(j+i)%L]<<(2*i);
    return x;
 }
 double trial(int j,int id,int mode,bool commit){
    auto &r=W[id];int a=pos[j];
    assert(P[r.offset[k]][a]==pos[(j+k)%L]);
    int b[6];
    Field v=u;
    for(int i=1;i<k;i++){
        int old=pos[(j+i)%L],nw=P[r.offset[i]][a];b[i]=nw;
        if(nw==old)continue;
        for(int g=0;g<N;g++)v[g]+=Z[nw][g]-Z[old][g];
    }
    double exact=0,linear=0;
    for(int g=0;g<N;g++){
        double d=u[g]-v[g];
        exact+=d/(u[g]*v[g]);
        if(mode==2)linear+=d/(u[g]*u[g]);
    }
    exact*=double(L)/N;
    if(commit && exact< -1e-13){
        Field A={};
        for(int i=0;i<buffer;i++){
            int site=pos[(j+i-(buffer-k)/2+L)%L];
            for(int g=0;g<N;g++)A[g]+=Z[site][g];
        }
        double local=0;
        for(int g=0;g<N;g++){
            double d=v[g]-u[g], F=L/u[g];
            local-=F*F*d*A[g]/(A[g]+d);
        }
        local/=L*N;
        assert(local>=exact-1e-14);
        if(local>=-1e-13){missed++;return exact;}
        ++accepted;
        increase+=(exact>1.e-13);
        for(int i=1;i<k;i++)pos[(j+i)%L]=b[i];
        for(int i=0;i<k;i++)w[(j+i)%L]=r.letter[i];
        u=v;
    }
    return exact;
 }
 void write(int seed,int preserve,int mode,int sweep){
    int down=-1,total=0;double best=0;
    if(false){
        down=0;
        for(int j=0;j<L;j++){
            int old=code(j);
            for(int t:groups[W[old].group])if(t!=old){
                double d=trial(j,t,mode,false);total++;down+=(d< -1e-13);best=min(d,best);
            }
        }
    }
    for(int i=0;i<L;i++)assert(pos[(i+1)%L]==idx[w[i]][pos[i]]);
    double K=0;
    for(int g=0;g<N;g++){
        double a=0;
        for(int i:pos)a+=Z[i][g];
        assert(abs(a-u[g])<1e-7);K+=L/a;
    }
    printf("%d %d %d %d %d %d %ld %ld %ld %d %d %.14g %.16g ",L,seed,k,preserve,buffer,sweep,eligible,accepted,missed,down,total,best,K/N);
    for(int i:pos)printf("%02x",i);printf("\n");
 }
};
int main(){
 assert(fread(P,sizeof P,1,stdin)==1&&fread(idx,sizeof idx,1,stdin)==1&&fread(Z,sizeof Z,1,stdin)==1);
 printf("L seed span counts mode sweeps eligible accepted missed downhill total best K path\n");
 for(int l:{125}){
    L=l;
    for(int i=0;i<(L==125?128:32);i++){
        int root;vector<int>w(L);
        assert(fread(&root,4,1,stdin)==1&&fread(w.data(),4,L,stdin)==size_t(L));
        for(int choice=0;choice<1;choice++){
            build(choice==1?3:6,choice==2);
            for(int m:{6,12,24,48,96,125}){buffer=m;int mode=1;
                mt19937_64 rng(81900000+100*L+i);
                State A(root,w);
                for(int it=0;it<=100*L;it++){
                    if(!it||it==L||it==10*L||it==100*L)A.write(i,choice==2,mode,it/L);
                    if(it==100*L)break;
                    int j=uniform_int_distribution<int>(0,L-1)(rng);
                    int old=A.code(j);
                    auto &opts=groups[W[old].group];
                    double z=generate_canonical<double,53>(rng);
                    int target=opts[min(int(z*opts.size()),int(opts.size())-1)];
                    if(target!=old){++A.eligible;A.trial(j,target,mode,true);}
                }
            }
        }
        fflush(stdout);
    }
 }
}
