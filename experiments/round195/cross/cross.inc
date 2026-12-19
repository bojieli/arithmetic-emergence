using Frame=array<array<double,25>,9>;
struct Measurement{
 double mismatch=10,powers[4]{};
 bool trigger=false,ready=false;
 Z filtered{};
};
struct Reader{
 double target[12],tol,weights[100];
 Z kernels[5][25];
 array<Z,793> history{};
 int next=0,filled=0;
 Reader(){
  for(auto &x:target)cin>>x;
  cin>>tol;
  for(auto &x:weights)cin>>x;
  for(int k=0;k<5;k++)for(int w=0;w<5;w++)for(int z=0;z<5;z++){
   int wave=k==4?w:((1+k/2)*z+(k%2)*w);
   kernels[k][5*w+z]=polar(.08,-tau*wave/5);
  }
 }
 Measurement receive(const Frame& values){
  Z f[4][5]{},v{};
  Measurement r;
  for(int i=0;i<5;i++)for(int j=0;j<25;j++){
   double row=values[i][j],col=values[i?4+i:0][j];
   f[0][i]+=row*kernels[0][j];f[1][i]+=col*kernels[1][j];
   f[2][i]+=row*kernels[2][j];f[3][i]+=col*kernels[3][j];
   v+=row*kernels[4][j];
  }
  history[next]=v/5.;next=(next+1)%793;filled=min(filled+1,793);
  double total=0,score=0;
  for(int k=0;k<4;k++){
   for(auto z:f[k])r.powers[k]+=norm(z);
   total+=r.powers[k];
  }
  if(total==0)return r;
  for(int k=0;k<4;k++){
   double p=r.powers[k],fourth=0;
   if(p<1e-8*total)return r;
   for(auto z:f[k])fourth+=norm(z)*norm(z);
   double diff=fourth/(p*p)-target[3*k];score+=diff*diff;
   for(int lag=1;lag<=2;lag++){
    double cov=0;for(int j=0;j<5;j++)cov+=real(conj(f[k][j])*f[k][(j+lag)%5]);
    diff=cov/p-target[3*k+lag];score+=diff*diff;
   }
  }
  r.mismatch=sqrt(score);r.trigger=r.mismatch<tol;r.ready=filled==793;
  if(r.trigger&&r.ready)for(int i=0;i<100;i++)r.filtered+=weights[i]*history[(next+8*i)%793];
  return r;
 }
};
