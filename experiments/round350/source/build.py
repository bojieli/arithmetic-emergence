from pathlib import Path
s=Path('base.cpp').read_text()
e=Path('../../round126/dynamic/evolve.cpp').read_text()
s='#include <algorithm>\n#include <fstream>\n'+s.replace('int main',e[e.index('using Vec='):e.index('int id=')]+'''int main''')
s=s[:s.index(' for(int j=1;j<n;j++)old')]+'''
 bool stat=mode=="stat"||mode=="breathe";
 if(stat){
  Profile p;ifstream inp("profiles.txt");assert(p.read(inp)&&N==1);
  double scale=mode=="stat"?1.:1.1,mass=0;
  for(int j=1;j<=n;j++){
    double r=h*j;
    u[j]=j<n?r*p.get(r/scale,p.a)*pow(scale,-1.5):0.;
    v[j]=r*p.get(r,p.b);mass+=h*norm(u[j]);
  }
  for(auto &z:u)z/=sqrt(mass);
 }
 for(int j=1;j<=n;j++)old[j]=v[j]+.5*dt*dt*(source(j)+(v[j-1]+v[j<n?j+1:j-1]-2*v[j])/(h*h));
 int d=lround(atof(argv[9])/h),start=lround(atof(argv[10])/dt),end=lround(atof(argv[11])/dt);
 assert(d<n&&ratio==.5&&steps>=end+2*d);
 V A(end+1),B(end+1),meas(end+1),deriv(end+1),init(end+1),scalar(end+1);
 if(stat)for(int i=start;i<=end;i++){
   double x=i*dt;int j=floor(x/h);
   if(j+2<n&&j>1)init[i]=-.5*((v[j+1]-v[j-1])*(1-(x/h-j))+(v[j+2]-v[j])*(x/h-j))/(2*h);
 }
 V kk={0.,1e-6,2e-6,4e-6,8e-6,16e-6,32e-6,64e-6,.000128,.000256,.000512,.001024,.002048,.004096,.008192,.016384,.032768,.065536,.131072};
 vector<V> sinc(kk.size(),V(n+1));
 for(int j=1;j<=n;j++)for(int l=0;l<kk.size();l++){
   double x=j*h*kk[l];sinc[l][j]=x==0?1.:sin(x)/x;
 }
 cout<<setprecision(16);
 for(int m=0;m<=steps;m++){
'''+s[s.index('  for(int j=1;j<n;j++){\n   double z=v'):]
s=s[:s.index('  double vr=')]+'''
  int i=m-2*d;
  if(i>=start&&i<=end)meas[i]=.25*((next[d]-old[d])/dt-(v[d+1]-v[d-1])/h);
  for(int j=max(1,(m-end+1)/2);j<=min(d,(m-start)/2)&&m>=start;j++){
   int l=m-2*j;double w=(j==d?.25:.5)*h*ir[j];
   A[l]+=w*norm(u[j]);B[l]-=w*beta*fifth(v[j])*ir[j]*ir[j]*ir[j];
  }
  for(int j=max(1,(start-m+1)/2);j<=min(n,(end-m)/2)&&m<=end;j++){
   int l=m+2*j;double w=(j==n?.25:.5)*h*ir[j];
   A[l]-=w*norm(u[j]);B[l]+=w*beta*fifth(v[j])*ir[j]*ir[j]*ir[j];
  }
  if(m>=start&&m<=end){
    V q(kk.size()),f(kk.size());double fv=0,fd=0;
    for(int j=1;j<=n;j++){
      double y=h*(j==n?.5:1.)*beta*pow(v[j]*ir[j],3)*v[j],z=-y*v[j];
      fv+=z;fd-=5*y*(next[j]-old[j])/(2*dt);
      if((m-start)%stride==0){
        double x=h*norm(u[j]);
        for(int l=0;l<kk.size();l++){q[l]+=x*sinc[l][j];f[l]+=z*sinc[l][j];}
      }
    }
    deriv[m]=fd;scalar[m]=fv;
    if((m-start)%stride==0){
      cout<<"S "<<m*dt;for(int l=0;l<kk.size();l++)cout<<" "<<q[l]<<" "<<f[l];cout<<"\\n";
    }
  }
'''+s[s.index('  if(m==steps)break;'):]
s=s.rstrip()[:-1]+'''
 for(int i=start;i<=end;i++)cout<<"A "<<i*dt<<" "<<A[i]<<" "<<B[i]<<" "<<meas[i]<<" "<<deriv[i]<<" "<<init[i]<<" "<<scalar[i]<<"\\n";
}
'''
Path('solver.cpp').write_text(s)
