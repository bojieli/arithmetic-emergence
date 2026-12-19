from pathlib import Path
s=Path('radial.cpp').read_text().replace('Wave=array<double,4>','Wave=array<double,5>').replace('argc!=4','argc!=5')
s=s.replace(' Source mass=', ''' int ref=atoi(argv[4]);
 double kr=K/(ref*ref);
 c=sqrt(a2*.04*(kr+25*(1+K-kr)));
 vector<double>br(R+1),lap(R+1);
 Source mass=''')
s=s.replace('  if(tick<start)', '''  for(int i=0;i<R;i++){
   double a=x[i?i-1:1][2],b=x[i][2],r=x[i+1][2];
   br[i]=(r-a)/(2*dx);
   lap[i]=(i?r-2*b+a+(r-a)/i:6*(r-b))/(dx*dx);
  }
  if(tick<start)''')
s=s.replace('double Z=0,J=0;', 'double Z=0,J=0,D=0;').replace('J+=weights[b][k]*y[k*W+j][3];','J+=weights[b][k]*y[k*W+j][3];D+=weights[b][k]*y[k*W+j][4];')
s=s.replace('printf(" %.17g %.17g",Z,J);','printf(" %.17g %.17g %.17g",Z,J,D);')
s=s.replace('    for(int k=0;k<4;k++){','''    double lapU=(analytic[w+1]-2*u+analytic[w-1])/(dx*dx);
    double dU=(analytic[w+1]-analytic[w-1])/(2*dx);
    double dB=(r+a)>0?((1-a)*br[r]+a*br[r+1])*(w-edge)/(r+a):0.;
    double lapB=(1-a)*lap[r]+a*lap[r+1];
    force[4]=-8*kr*.04*a3*m0*(q[2]*lapU+u*lapB+dU*dB);
    for(int k=0;k<5;k++){''')
Path('approx.cpp').write_text(s)
