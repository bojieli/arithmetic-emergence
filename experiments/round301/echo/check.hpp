template<class Get> void full(Get edges,int m,int n,int q,int N,P truth,int t,double den,double g){
 vector<vector<Edge>> all;
 int H=N*N;
 for(int i=0;i<H;i++)all.push_back(edges(i));
 auto filter=[&](int i,const V& x){
  double sum=0;
  for(auto& e:all[i])sum+=e.w*(x[i]-x[e.j]);
  return x[i]-sum/den;
 };
 P a(m);iota(a.begin(),a.end(),0);
 for(int b:{1,2,3}){
  V x(H*m),v(H*m),y(H*m),M(H),R(H),S(H),f(H);
  x[0]=.1;x[b]=-.1;
  for(int time=0;time<2;time++){
   double A=.2*log(time?35.209983648649875:84.79318771573914)-.8;
   for(int i=0;i<H;i++)M[i]=accumulate(x.begin()+m*i,x.begin()+m*(i+1),0.)/m;
   for(int i=0;i<H;i++){S[i]=filter(i,M);f[i]=S[i]/sqrt(1+S[i]*S[i]);}
   for(int i=0;i<H;i++){
    double r=0;
    for(int j:a){
     int z=m*i+j;double w=A*x[z],u=0,h=0;
     for(auto& e:all[i]){
      int l=e.j,k=m*l+e.p[j];
      double dx=x[z]-x[k],dc=dx-M[i]+M[l],ds=S[i]-S[l];
      w+=e.w*(-dx+g*(f[i]+f[l])*dc);
      h+=e.w*(f[i]+f[l])*ds;
      u+=.5*e.w*(dc*dc+ds*ds);
     }
     y[z]=2*x[z]-v[z]+.04*w;
     r+=g*(h+u/pow(1+S[i]*S[i],1.5))-pow(S[i],5)/pow(n,4);
    }
    R[i]=r/m;
   }
   for(int i=0;i<H;i++){double add=.04*filter(i,R);for(int j:a)y[m*i+j]+=add;}
   swap(v,x);swap(x,y);
   double avg=accumulate(x.begin()+m*t,x.begin()+m*(t+1),0.)/m,out=0;
   for(int j:a)out+=pow(x[m*t+j]-avg,2);
   cout<<m<<' '<<q<<' '<<n<<' '<<b<<' '<<time+1<<' '<<out<<'\n';
  }
 }
}
