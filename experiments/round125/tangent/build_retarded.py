from pathlib import Path
s=Path('tangent.cpp').read_text().replace('const int n=', '''int d,count;
 double beta;
 cin>>d>>beta>>count;
 const double c=sqrt(.04*(25+K));
 const int n=''')
s=s.replace('for(int t=0;t<40;t++){','''vector<double> B(n*n*n);
 for(int t=0;t<40;t++){
  double T=64+.2*t,dr=10./count;
  vector<double> grid(120*count/10+1);
  for(size_t j=1;j<grid.size();j++){
   double r=j*dr,u=0;
   for(int k=0;k<count;k++){
    double tau=T*(k+.5)/count,h=hypot(7.5,beta*tau/7.5);
    double a=(r-c*(T-tau))/h,b=(r+c*(T-tau))/h;
    u+=(exp(-a*a)-exp(-b*b))/h;
   }
   grid[j]=c*d*T*u/(sqrt(M_PI)*r*count);
  }
  vector<double> shell(360000);
  for(int j=0;j<int(shell.size());j++){
   double z=.2*sqrt(double(j))/dr;
   int k=int(z);double f=z-k;
   shell[j]=grid[k]+(grid[k+1]-grid[k])*f;
  }
  for(int w=-radius-5;w<=radius+5;w++)for(int y=-radius-5;y<=radius+5;y++)for(int x=-radius-5;x<=radius+5;x++)
   B[idx(x,y,w)]=shell[x*x+y*y+(5*d+w)*(5*d+w)];
''')
s=s.replace('Z m=2*(1-.2*w/48)*a+(.2*K*(v[step].a-v[-step].a)+(v[5*step].a-v[-5*step].a))/48.;','''auto delta=[&](int k,Z phase=Z(1.,0.)){return (B[i]-B[i+k])*phase*v[k].a;};
   Z u=phases[x+radius];
   Z m=2*B[i]*a+K*(delta(1)+delta(-1)+delta(n,u)+delta(-n,conj(u))+delta(step)+delta(-step))
      +delta(5)+delta(-5)+delta(5*n)+delta(-5*n)+delta(5*step)+delta(-5*step);''')
s=s.replace('slope+=48*','slope+=d*').replace('centroid+=48*','centroid+=d*')
Path('retarded.cpp').write_text(s)
