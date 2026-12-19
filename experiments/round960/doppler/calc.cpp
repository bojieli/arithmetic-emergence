// Folded radial source dipole and receiver monopole. R911 supplies the scalar drive.
#define main previous
#include "../../round858/memory/foldbase.cpp"
#undef main
double D;
int wt[N];
void step5(Row& x,const V&s,int t){
 for(int k=0;k<N;k++){
  auto p=x.f.data()+k*L,q=x.v.data()+k*L;
  for(int i=0;i<L-2;i++){
   double d=lap(p,i);
   if(!i)d*=5./3.;
   else d+=(16*(p[i+1]-p[i-1])-2*(p[i+2]-p[abs(i-2)]))/(12*h*h*i);
   double a=d-s[k*L+i];
   q[i]=t?2*p[i]-q[i]+dt*dt*a:p[i]+dt*(q[i]+.5*dt*a);
  }
 }
 x.f.swap(x.v);
}

void translate(Row&F,V&B,bool incoming) {
 V a(L),b(L),c(L);
 for(int k=0;k<N;k++)for(int i=0;i<L;i++)a[i]+=F.f[k*L+i]*wt[k]/125.;
 for(int i=1;i<L;i++){
  b[i]=b[i-1]+.5*((i-1)*a[i-1]+i*a[i]);
  c[i]=c[i-1]+.5*((i-1.)*(i-1)*(i-1)*a[i-1]+double(i)*i*i*a[i]);
 }
 auto I=[&](double x,double K,double sign){
  int i=int(x);if(i>=L-1)return K*b[L-1]+sign*c[L-1];
  double y=x-i;
  double v=i*a[i]*(K+sign*i*i),w=(i+1)*a[i+1]*(K+sign*(i+1)*(i+1));
  return K*b[i]+sign*c[i]+y*(v+.5*y*(w-v));
 };
 B[0]=incoming?0:-D*h*(a[int(D)]+(D-int(D))*(a[int(D)+1]-a[int(D)]));
 for(int i=1;i<L;i++){
  double K=incoming?(-D*D-i*i):(i*i-D*D);
  double sign=incoming?1:-1;
  B[i]=(I(D+i,K,sign)-I(abs(D-i),K,sign))/(4*D*D*i)*(incoming?3./(h*i*i):h);
 }
}
void project(Row &F, V &B, bool dip, double d){
 V b(L),g(L),av(L);
 for(int k=0;k<N;k++)for(int i=0;i<L;i++)av[i]+=F.f[k*L+i]*(wt[k]/125.);
 for(int k=0;k<N;k++){
  for(int i=0;i<L;i++){
   g[i]=(F.f[k*L+i]-av[i])*i;
   if(i)b[i]=b[i-1]+.5*(g[i-1]+g[i]);
  }
  auto I=[&](double x){
   int i=int(x);if(i>=L-1)return b.back();
   double y=x-i;return b[i]+y*(g[i]+.5*y*(g[i+1]-g[i]));
  };
  int j=int(d);B[k*L]=(dip?-d*h:1.)*((1-(d-j))*(F.f[k*L+j]-av[j])+(d-j)*(F.f[k*L+j+1]-av[j+1]));
  for(int i=1;i<L;i++)B[k*L+i]=(I(d+i)-I(abs(d-i)))/(2*d*i);
  if(dip){
   for(int i=1;i<L;i++)b[i]=b[i-1]+.5*(g[i-1]*(i-1)*(i-1)+g[i]*i*i);
   for(int i=1;i<L;i++)g[i]*=i*i;
   for(int i=1;i<L;i++)B[k*L+i]=h/(2*d)*((i*i-d*d)*B[k*L+i]-(I(d+i)-I(abs(d-i)))/(2*d*i));
  }
 }
}
void force(Row &F,V &m,V &u){
 for(int j=0;j<N*L;j++){double x=F.f[j];u[j]=x*(2+x);}
 graph(u,m);
 for(int j=0;j<N*L;j++)u[j]=.5*m[j]*(1+F.f[j]);
}
void tangent(Row&F,Row&Y,V&B,V&m,int n,bool dip) {
 static V v(N*L),w(N*L),mb(N*L);
 graph(B,mb);
 for(int j=0;j<N*L;j++)v[j]=(1+F.f[j])*(Y.f[j]+B[j]);
 graph(v,w);
 for(int j=0;j<N*L;j++)v[j]=.5*m[j]*(Y.f[j]+B[j])+(1+F.f[j])*w[j]-mb[j];
 if(dip)step5(Y,v,n);else Y.step(v,n);
}
int main(int argc,char**argv){
 L=atoi(argv[1]);h=atof(argv[2]);dt=atof(argv[3]);int T=atoi(argv[4]);D=atof(argv[5])/.712768189823743/h;
 Row S,R,Y,Z,U;
 if(fread(idx,4,N*5,stdin)!=N*5||fread(wt,4,N,stdin)!=N)return 1;
 for(auto p:{&S.f,&S.v,&R.f,&R.v})if(fread(p->data(),8,N*L,stdin)!=N*L)return 2;
 V X(lround(T/dt)+1);if(fread(X.data(),8,X.size(),stdin)!=X.size())return 3;
 V B(N*L),C(N*L),E(N*L),G(N*L),m(N*L),u(N*L),gate(L);
 bool mono=argc>8&&argv[8][0]=='m';bool clean=argc>9;Row Born,Delta;V fb(N*L);bool sample=atoi(argv[7]);
 for(int i=0;i<L;i++){double w=min(1.,max(0.,(atof(argv[6])+8-i*h*.712768189823743)/16));gate[i]=w*w*w*(10+w*(-15+6*w));}
 for(int n=0;n<=lround(T/dt);n++){
  if(mono){
   // Translate only the scalar.
   V a(L),b(L);
   for(int k=0;k<N;k++)for(int i=0;i<L;i++)a[i]+=R.f[k*L+i]*(wt[k]/125.);
   for(int i=1;i<L;i++)b[i]=b[i-1]+.5*((i-1)*a[i-1]+i*a[i]);
   auto I=[&](double x){int j=int(x);if(j>=L-1)return b.back();double y=x-j;return b[j]+y*(j*a[j]+.5*y*((j+1)*a[j+1]-j*a[j]));};
   B[0]=a[int(D)]+(D-int(D))*(a[int(D)+1]-a[int(D)]);
   for(int i=1;i<L;i++)B[i]=(I(D+i)-I(abs(D-i)))/(2*D*i);
  }else translate(R,B,true);
  for(int i=0;i<L;i++)B[i]*=gate[i];
  for(int k=1;k<N;k++)copy(B.begin(),B.begin()+L,B.begin()+k*L);
  if(clean){
   for(int j=0;j<N*L;j++)Delta.f[j]=Y.f[j]-Born.f[j];
   project(Delta,C,!mono,D);
   graph(Born.f,fb);graph(S.f,Delta.f);
   for(int j=0;j<N*L;j++)fb[j]+=2*B[j]*Delta.f[j];
   if(mono)Born.step(fb,n);else step5(Born,fb,n);
  }else project(Y,C,!mono,D);
  if(sample){
   project(S,E,false,D-X[n]/h);project(S,G,false,D);
   for(int j=0;j<N*L;j++)E[j]-=G[j];
  }
  if(n%lround(1./dt)==0){
   R.save();Z.save();if(mono){S.save();Y.save();}else U.save();for(auto v:{C.data(),E.data()})for(int k=0;k<N;k++)fwrite(v+k*L,8,1,stdout);
  }
  force(S,m,u);tangent(S,Y,B,m,n,!mono);S.step(u,n);
  force(R,m,u);tangent(R,Z,C,m,n,false);if(sample)tangent(R,U,E,m,n,false);R.step(u,n);
 }
}
