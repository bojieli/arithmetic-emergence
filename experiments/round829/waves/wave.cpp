#include "../../round822/local/path.hpp"
#include <cstdlib>
Field B[N];
double cutoff=1.e-13;bool sixth=false;int this_seed;
struct Wave: State{
 vector<Field> S,V,F;
 int n,mode,hz,first=0,neg=0; double dt,work=0,shadowwork=0,maxcost=0,initial=0,sh0=0;
 Wave(int root,const vector<int>&src,int m,int h):State(root,src),S(L),V(L),F(L),n(m==2?1:N),mode(m),hz(h),dt(1./hz){
   double total=0,sum=0;
   for(int i=0;i<L;i++){double x=(i-62)/6.;
      double t=m==3?((i%2)?1.:-1.):exp(-x*x/2);
      V[i][0]=t;sum+=t;}
   for(int i=0;i<L;i++){V[i][0]-=sum/L;total+=V[i][0]*V[i][0];}
   for(int i=0;i<L;i++)for(int g=0;g<n;g++){
      V[i][g]=mode?V[i][0]*(g?1.:sqrt(.9495*L*N/(n*total))):0;
      S[i][g]=mode?0:1;F[i][g]=B[pos[i]][g]*S[i][g];
   }
   initial=energy();sh0=initial-corr();
   assert(abs(initial-.9495)<1.e-10);
 }
 double energy(){
  double e=0;for(int i=0;i<L;i++)for(int g=0;g<n;g++)e+=S[i][g]*F[i][g]+V[i][g]*V[i][g];return e/(L*N);
 }
 double corr(){
  if(sixth)return 0;
  double e=0;for(int i=0;i<L;i++)for(int g=0;g<n;g++){double a=F[i][g]-F[(i+L-1)%L][g];e+=a*a;}return .25*dt*dt*e/(L*N);
 }
 void sub(){
   for(int i=0;i<L;i++){
    auto &v=V[i],&r=F[i],&l=F[i?i-1:L-1];
    for(int g=0;g<n;g++)v[g]+=.5*dt*(r[g]-l[g]);
   }
   for(int i=0;i<L;i++){
    auto &s=S[i],&f=F[i],&b=B[pos[i]],&r=V[i==L-1?0:i+1],&l=V[i];
    for(int g=0;g<n;g++){s[g]+=dt*(r[g]-l[g]);f[g]=b[g]*s[g];}
   }
   for(int i=0;i<L;i++){
    auto &v=V[i],&r=F[i],&l=F[i?i-1:L-1];
    for(int g=0;g<n;g++)v[g]+=.5*dt*(r[g]-l[g]);
   }
 }
 void tick(){
   if(!sixth){sub();return;}
   const double s1=.7845136104775573,s2=.2355732133593581,s3=-1.177679984178871;
   double d=dt;
   for(double r:{s1,s2,s3,1.-2*(s1+s2+s3),s3,s2,s1}){
     dt=d*r;sub();
   }
   dt=d;
 }
 void output(int seed,int it){
  double e=energy(),sh=e-corr(),E=0,defect=0;
  for(int g=0;g<n;g++){
   double u=0;
   for(int j=0;j<L;j++){u+=S[j][g];E+=V[j][g]*V[j][g];}
   defect=max(defect,abs(u/L-(mode?0.:1.)));
  }
  assert(defect<1.e-9&&(sixth||abs(sh-sh0-shadowwork)<1.e-9));
  for(int i=0;i<L;i++)assert(pos[(i+1)%L]==idx[w[i]][pos[i]]);
  printf("%d %d %d %d %ld %ld %ld %d %.15g %.15g %.15g %.15g %.15g %.15g %.15g %.15g ",seed,mode,hz,it,eligible,accepted,increase,first,work,maxcost,e,E/(L*N),e-initial-work,shadowwork,sh-sh0-shadowwork,defect);
  for(int i:pos)printf("%02x",i);printf(" ");
 }
 bool offer(int j,int target,int it){
  ++eligible;
  auto &r=W[target];double dE=0;int nw[6];
  for(int i=0;i<k;i++){
    int h=(j+i)%L;nw[i]=P[r.offset[i]][pos[j]];
    auto &b=B[pos[h]],&c=B[nw[i]],&s=S[h];
    for(int g=0;g<n;g++)dE+=(c[g]-b[g])*s[g]*s[g];
  }
  dE/=N*L;
  if(dE>=-cutoff)return false;
  if(getenv("LOG")) fprintf(stderr,"%d %d %d %d %.14g\n",this_seed,mode,it,j,dE);
  double a=corr();trial(j,target,0,true);
  if(!first)first=it;
  work+=dE;maxcost=min(maxcost,dE);
  for(int i=0;i<k;i++){int h=(j+i)%L;for(int g=0;g<n;g++)F[h][g]=B[pos[h]][g]*S[h][g];}
  shadowwork+=dE+a-corr();
  return true;
 }
};
int main(int argc,char**argv){
 assert(fread(P,sizeof P,1,stdin)==1&&fread(idx,sizeof idx,1,stdin)==1&&fread(Z,sizeof Z,1,stdin)==1);
 for(int i=0;i<N;i++)for(int g=0;g<N;g++)B[i][g]=1/Z[i][g];
 if(getenv("COST"))cutoff=atof(getenv("COST"));
 sixth=getenv("SIXTH");
 L=125;build(6,false);
 int trials=atoi(argv[2]),hz=atoi(argv[3]);double cadence=atof(argv[4]);
 printf("seed mode hz it eligible accepted increases first work minimum E kinetic drift shadowwork shadowdrift strainError path sham\n");
 for(int i=0;i<atoi(argv[1]);i++){
  this_seed=i;int root;vector<int>src(L);
  assert(fread(&root,4,1,stdin)==1&&fread(src.data(),4,L,stdin)==size_t(L));
  for(int a=5;a<argc;a++){
   int m=atoi(argv[a]);
   mt19937_64 rng(81900000+100*L+i),alt(82900000+100*L+i);
   Wave A(root,src,m,hz);State Q(root,src);
   for(int it=1;it<=trials;it++){
    for(int j=0;j<lround(hz*cadence);j++)A.tick();
    int j=uniform_int_distribution<int>(0,L-1)(rng),old=A.code(j);
    auto &opts=groups[W[old].group];double z=generate_canonical<double,53>(rng);
    int target=opts[min(int(z*opts.size()),int(opts.size())-1)];
    if(target!=old&&A.offer(j,target,it)){
      int old2=Q.code(j);
      auto &q=groups[W[old2].group];
      if(q.size()>1){
       int v;
       do{v=q[uniform_int_distribution<int>(0,q.size()-1)(alt)];}while(v==old2);
       Q.trial(j,v,0,true);
      }
    }
    if(it==32||it==125||it==500||it==trials){
     A.output(i,it);for(int v:Q.pos)printf("%02x",v);printf("\n");
    }
   }
  }
  fflush(stdout);
 }
}
