from pathlib import Path
def replace(name,*pairs):
 p=Path(name);s=p.read_text()
 for a,b in pairs:
  assert a in s,a
  s=s.replace(a,b)
 p.write_text(s)
for name in ('launch.py','fetch.py'):
 replace(name,('1298','1301'))
for name in ('jobs.py','launch.py','start.sh'):replace(name,('weak','equilibrium'))
replace('launch.py',("'jobs.py',","'jobs.py','profile.txt','params.txt',"))
replace('jobs.py',('ae1297','ae1298'),('   yield rank,(1.25,h,d,0,1,rank+89)','   for s in [1.25,1.125,1,1.5]:yield rank,(s,h,d,0,1,rank+65)'))
replace('monitor.py',('>=72','>=288'))
p=Path('equilibrium.cu');s=p.read_text().replace('W=16*s,A=.08/(s*s)','W=20,A=.0512').replace('T=lround(3072*s*s)','T=4800').replace('?.0003:c==1?.0005:c==2?.0007:.001','?.001:c==1?.003:c==2?.006:.01')
s=s[:s.index(' for(int i=1;i<=n;i++){')]+''' double u0,u1,tail;
 FILE* params=fopen("params.txt","r");
 if(!params||fscanf(params,"%lf%lf%lf",&u0,&u1,&tail)!=3)return 4;
 fclose(params);
 double f0=sqrt(m0*m0-(m0*m0-u0*u0)/(s*s)),f1=sqrt(m1*m1-(m1*m1-u1*u1)/(s*s));
 vector<double> tab(8193*3);
 FILE* file=fopen("profile.txt","r");
 if(!file)return 4;
 for(int k=0;k<=8192;k++){
  double t;
  if(fscanf(file,"%lf%lf%lf%lf",&t,&tab[k*3],&tab[k*3+1],&tab[k*3+2])!=4||t!=k*.125)return 4;
 }
 fclose(file);
 for(int i=1;i<=n;i++){
  double r=i*h,G=r*A*exp(-.5*r*r/(W*W)),y=r/s;
  auto interp=[&](int j){
   if(y>1024)return j==0?tail/y:0.;
   int k=clamp(int(8*y)-1,0,8189);
   double result=0;
   for(int b=0;b<4;b++){
    double v=tab[(k+b)*3+j];
    for(int c=0;c<4;c++)if(c!=b)v*=(8*y-k-c)/(b-c);
    result+=v;
   }
   return result;
  };
  double U=interp(0)/(s*s),A0=interp(1)/(s*s),A1=interp(2)/(s*s);
  for(int j=0;j<125;j++){
   int z=i*125+j;
   x[z]=r*(-U+A0*r0[j%25]+A1*r1[j%25]);p[z]=r*(A0*f0*i0[j%25]+A1*f1*i1[j%25]);
'''+s[s.index('   for(int c=0;c<4;c++){',s.index('   x[z]=r*')):]
p.write_text(s)
for n in ['score.py','analyze.py']:replace(n,('.0003,.0005,.0007,.001','.001,.003,.006,.01'))
replace('analyze.py',('  rng=np.random','''  amp,inc,_=forward
  phase=np.cumsum(inc,axis=0)
  age=(phase[2399:,i]-phase[2399,i])/(phase[2399,0]/1200)
  err=(age[2400:]-age[:-2400])/1200-1
  rates=np.abs(np.column_stack((err,err[:,0]-err[:,1]))).max(0)
  rng=np.random'''),('dict(window=w','dict(rate0=float(rates[0]),rate1=float(rates[1]),pair=float(rates[2]),window=w'))
