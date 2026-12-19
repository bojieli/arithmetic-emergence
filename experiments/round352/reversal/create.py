from pathlib import Path
s=Path('base.cpp').read_text().replace('#include <cmath>','#include <cmath>\n#include <random>')
s=s.replace('double flux=','auto init=u; int kind=atoi(argv[9]); mt19937 rng(kind); double flux=')
s=s.replace('  double vr=', '''  if(m==steps/2 && kind){
    bool flip=true;
    for(int j=1;j<=n;j++){
      u[j]=conj(u[j]);
      if(int(j*h/8)!=int((j-1)*h/8))flip=(rng()%2);
      if(kind==1 || (kind>=3 && (j*h<=350 || (kind>=4 && flip))))swap(next[j],old[j]);
    }
  }
  double vr=''')
s=s.replace('if(m%stride==0)','if(m%stride==0)').replace('   cout<<t', '''   double err=0,tv=0;
   for(int j=1;j<n;j++){err+=norm(u[j]-conj(init[j]))*h; tv+=abs(norm(u[j])-norm(init[j]))*h/2;}
   cout<<h<<" "<<kind<<" "<<sqrt(err)<<" "<<tv;
   for(int w:{10,20,40}){
     V bins(int(R/w)+1);
     for(int j=1;j<n;j++)bins[int(j*h/w)]+=norm(u[j])*h;
     double H=0;for(double p:bins)if(p>0)H-=p*log(p);
     cout<<" "<<H;
   }
   cout<<" "<<t''')
Path('experiment.cpp').write_text(s)
s=s.replace('mt19937 rng(kind)','mt19937 rng(kind-3)').replace('if(kind==1 ||','if(kind==1 || kind==12 ||')
s=s.replace('  double vr=', '''  if(m==steps/2 && kind==12){
    V A(n+1),B(n+1);
    double a=0,b=0,d=0;
    for(int j=1;j<n;j++){
      double r=j*h;
      if(abs(r-540)<150)A[j]=pow(cos(pi*(r-540)/300),2);
      if(abs(r-840)<150)B[j]=pow(cos(pi*(r-840)/300),2);
      double w=(next[j]-old[j])/(2*dt);
      a+=w*A[j];b+=w*B[j];d+=A[j]*A[j];
    }
    for(int j=1;j<n;j++){
      double step=dt*((-b-a)*A[j]+(a-b)*B[j])/d;
      next[j]+=step;old[j]-=step;
    }
  }
  double vr=''')
s=s.replace('<<E50<<','''<<E50;
   Z overlap=0.;double residual=0;
   for(int j=1;j<n;j++)overlap+=u[j]*init[j];
   for(int j=1;j<n;j++)residual+=h*norm(u[j]-polar(1.,arg(overlap))*conj(init[j]));
   cout<<" "<<sqrt(residual)<<''')
Path('experiment.cpp').write_text(s)
