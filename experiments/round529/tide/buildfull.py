s=open('mirror2.cpp').read()
s=s.replace('for(int n=0;n<=nt;n++){','''int F=60*M*2*25;
 vector<float> c(F),d(F),e(F),f(F);
 if(fread(d.data(),4,F,stdin)!=F)return 5;
 for(int n=0;n<=nt;n++){
  if(n%20==0){
   c=d;d=e;e=f;
   if(n==0){
    if(fread(d.data(),4,F,stdin)!=F)return 6;
    if(fread(e.data(),4,F,stdin)!=F)return 7;
   }
   if(n+40<=nt&&fread(f.data(),4,F,stdin)!=F)return 8;
  }
  double s=(n%20)*dt;
  double b0=-s*(s-1)*(s-2)/6,b1=(s+1)*(s-1)*(s-2)/2,b2=-(s+1)*s*(s-2)/2,b3=(s+1)*s*(s-1)/6;
''')
s=s.replace('for(int q=0;q<Q;q++){','''if(i<60){
    for(int m=0;m<M;m++)for(int j=0;j<25;j++){
      int a=(i*M+m)*50+j;
      u[m][j]+=b0*c[a]+b1*d[a]+b2*e[a]+b3*f[a];
      a+=25;
      g[m][j]-=b0*c[a]+b1*d[a]+b2*e[a]+b3*f[a];
    }
   }
   for(int q=0;q<Q;q++){''')
open('full.cpp','w').write(s)
