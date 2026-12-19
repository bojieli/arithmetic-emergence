#define main previous
#include "../../round858/memory/foldbase.cpp"
#undef main
double D;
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
void evolve(Row&F,Row&Y,V&B,int n,bool subtract) {
 static V u(N*L),m(N*L),v(N*L),w(N*L),mb(N*L);
 graph(B,mb);
 if(subtract){
   V halo(L,1.),my(N*L);
   graph(Y.f,my);
   for(int k=0;k<N;k++)for(int i=0;i<L;i++)halo[i]+=F.f[k*L+i]*wt[k]/125.;
   for(int k=0;k<N;k++)for(int i=0;i<L;i++)mb[k*L+i]+=fmin(1.,fmax(0.,(i*h*.712768189823743-120.)/20.))*(halo[i]*halo[i]-1)*my[k*L+i];
 }
 for(int k=0;k<N;k++)for(int i=0;i<L;i++){
  int j=k*L+i;double x=F.f[j];u[j]=x*(2+x);v[j]=(1+x)*(Y.f[j]+B[j]);
 }
 graph(u,m);graph(v,w);
 for(int k=0;k<N;k++)for(int i=0;i<L;i++){
  int j=k*L+i;double x=1+F.f[j];
  u[j]=.5*m[j]*x;v[j]=.5*m[j]*(Y.f[j]+B[j])+x*w[j]-mb[j];
 }
 F.step(u,n);Y.step(v,n);
}
int main(int argc,char**argv){
 L=atoi(argv[1]);h=atof(argv[2]);dt=atof(argv[3]);int T=atoi(argv[4]);
 D=atof(argv[5])/.712768189823743/h;
 Row S,R,Y,Z;
 if(fread(idx,4,N*5,stdin)!=N*5||fread(wt,4,N,stdin)!=N)return 1;
 for(auto p:{&S.f,&S.v,&R.f,&R.v})if(fread(p->data(),8,N*L,stdin)!=N*L)return 2;
 V B(N*L),C(N*L);
 int code=atoi(argv[6]);
 for(int n=0;n<=lround(T/dt);n++){
  translate(R,B,code&1);translate(Y,C,code&2);
  if(n%lround(1./dt)==0){
   R.save();Z.save();S.save();Y.save();for(auto v:{B.data(),C.data()})for(int k=0;k<N;k++)fwrite(v+k*L,8,1,stdout);
  }
  evolve(S,Y,B,n,true);evolve(R,Z,C,n,false);
 }
}
