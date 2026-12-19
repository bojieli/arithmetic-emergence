void plain(Row&F,Row&Y,V&B,int n) {
 static V u(N*L),m(N*L),v(N*L),w(N*L);
 for(int k=0;k<N;k++)for(int i=0;i<L;i++){
  int j=k*L+i;double x=F.f[j],y=x+Y.f[j]+B[i];u[j]=x*(2+x);v[j]=y*(2+y);
 }
 graph(u,m);graph(v,w);
 for(int k=0;k<N;k++)for(int i=0;i<L;i++){
  int j=k*L+i;double x=1+F.f[j];
  u[j]=.5*m[j]*x;v[j]=.5*w[j]*(x+Y.f[j]+B[i])-u[j];
 }
 F.step(u,n);Y.step(v,n);
}
void source(Row&S,Row&Y,Row&P,V&B,V&A,int n,int model){
 static V u(N*L),m(N*L),v(N*L),w(N*L),f(N*L),g(N*L),q(N*L),d(N*L);
 for(int k=0;k<N;k++)for(int i=0;i<L;i++){
  int j=k*L+i;double x=S.f[j],y=x+Y.f[j]+B[i],p=P.f[j]+A[i];
  u[j]=x*(2+x);v[j]=y*(2+y);f[j]=(1+y)*p;q[j]=p*p;
 }
 graph(u,m);graph(v,w);graph(f,g);
 if(model>=2)graph(q,d);
 for(int k=0;k<N;k++)for(int i=0;i<L;i++){
  int j=k*L+i;double x=1+S.f[j],y=x+Y.f[j]+B[i],p=P.f[j]+A[i],r=h*i;
  double e=model>=2?r*r:0;
  u[j]=.5*m[j]*x;v[j]=.5*w[j]*y-u[j]+e/6*(d[j]*y+2*g[j]*p);
  f[j]=.5*w[j]*p+g[j]*y+.3*e*d[j]*p;
 }
 S.step(u,n);Y.step(v,n);step5(P,f,n);
}
int main(int argc,char**argv){
 L=atoi(argv[1]);h=atof(argv[2]);dt=atof(argv[3]);int T=atoi(argv[4]);
 D=atof(argv[5])/.712768189823743/h;
 int model=atoi(argv[6]);
 Row S,R,Y,P,Z;
 if(fread(idx,4,N*5,stdin)!=N*5||fread(wt,4,N,stdin)!=N)return 1;
 for(auto p:{&S.f,&S.v,&R.f,&R.v})if(fread(p->data(),8,N*L,stdin)!=N*L)return 2;
 V B(L),A(L),C(L),U(L),V1(L),back(L);
 for(int n=0;n<=lround(T/dt);n++){
  translate(R,B);translate(S,C);
  if(model>=0)translate(Y,U);
  if(model>=1){dip(R,A,true);dip(P,V1,false);}
  for(int i=0;i<L;i++)back[i]=C[i]+U[i]+V1[i];
  if(n%lround(1./dt)==0){
   R.save();Z.save();
   for(auto p:{&C,&U,&V1})fwrite(p->data(),8,1,stdout);
  }
  if(model>=1)source(S,Y,P,B,A,n,model);else plain(S,Y,B,n);
  plain(R,Z,back,n);
 }
}
