#define main previous
#include "../../round858/memory/foldbase.cpp"
#undef main
double D,cut,cut2; V mask;double amp;
int wt[N];

void translate(Row&F,V&B,bool full){
 V a(L),b(L);
 if(!full)for(int k=0;k<N;k++)for(int i=0;i<L;i++)a[i]+=F.f[k*L+i]*wt[k]/125.;
 for(int k=0;k<(full?N:1);k++){
  if(full)copy(F.f.begin()+k*L,F.f.begin()+(k+1)*L,a.begin());
 for(int i=1;i<L;i++)b[i]=b[i-1]+.5*((i-1)*a[i-1]+i*a[i]);
 auto I=[&](double x){
  int i=int(x);if(i>=L-1)return b[L-1];
  double y=x-i;
  return b[i]+y*(i*a[i]+.5*y*((i+1)*a[i+1]-i*a[i]));
 };
 B[k*L]=a[int(D)]+(D-int(D))*(a[int(D)+1]-a[int(D)]);
 for(int i=1;i<L;i++)B[k*L+i]=(I(D+i)-I(abs(D-i)))/(2*D*i);
}
 if(!full)for(int k=1;k<N;k++)copy(B.begin(),B.begin()+L,B.begin()+k*L);
}
void evolve(Row&F,Row&Y,V&B,int n,double radius,bool source) {
 static V u(N*L),m(N*L),v(N*L),w(N*L),mb(N*L);
 if(radius>0)for(int i=0;i<L;i++){
  double w=fmin(1.,fmax(0.,.5+(radius-i*h*.712768189823743)/16));
  w=w*w*w*(10+w*(-15+6*w));
  for(int k=0;k<N;k++)B[k*L+i]*=w;
 }
 graph(B,mb);
 for(int k=0;k<N;k++)for(int i=0;i<L;i++){
  int j=k*L+i;double x=F.f[j];u[j]=x*(2+x);v[j]=(1+x)*(Y.f[j]+B[j]);
 }
 graph(u,m);graph(v,w);
 for(int k=0;k<N;k++)for(int i=0;i<L;i++){
  int j=k*L+i;double x=1+F.f[j];
  u[j]=.5*m[j]*x;v[j]=.5*m[j]*(Y.f[j]+B[j])+x*w[j]-mb[j];
 }
 if(true){
    static V aa(N*L),bb(N*L),ma(N*L),mbb(N*L);
    for(int j=0;j<N*L;j++){
     double r=Y.f[j]+(source?amp:1.)*B[j],x=r+F.f[j];aa[j]=x*(2+x);bb[j]=r*(2+r);
    }
    graph(aa,ma);graph(bb,mbb);
    for(int k=0;k<N;k++)for(int i=0;i<L;i++){
     int j=k*L+i;double r=Y.f[j]+(source?amp:1.)*B[j],x=r+F.f[j];
     double g=source?mask[i]:0;v[j]=(1-g)*(.5*(1+x)*ma[j]-u[j])+g*(.5*(1+r)*mbb[j]);
    }
 }
 F.step(u,n);Y.step(v,n);
}
int main(int argc,char**argv){
 L=atoi(argv[1]);h=atof(argv[2]);dt=atof(argv[3]);int T=atoi(argv[4]);
 D=atof(argv[5])/.712768189823743/h;
 amp=atof(argv[10]);mask.resize(L);
 for(int i=0;i<L;i++){
  double q=min(1.,max(0.,(atof(argv[9])+8-i*h*.712768189823743)/16));
  mask[i]=q*q*q*(10+q*(-15+6*q));
 }
 Row S,R,Y,Z;
 if(fread(idx,4,N*5,stdin)!=N*5||fread(wt,4,N,stdin)!=N)return 1;
 for(auto p:{&S.f,&S.v,&R.f,&R.v})if(fread(p->data(),8,N*L,stdin)!=N*L)return 2;
 V B(N*L),C(N*L),direct(N*L);
 int code=atoi(argv[6]);cut=atof(argv[7]);cut2=atof(argv[8]);
 for(int n=0;n<=lround(T/dt);n++){
  translate(R,B,code&1);translate(Y,C,false);translate(S,direct,false);
  for(int j=0;j<N*L;j++)C[j]+=direct[j];
  if(n%lround(1./dt)==0){
   R.save();Z.save();S.save();Y.save();for(auto v:{B.data(),C.data()})for(int k=0;k<N;k++)fwrite(v+k*L,8,1,stdout);
  }
  evolve(S,Y,B,n,cut,true);evolve(R,Z,C,n,cut2,false);
 }
}
