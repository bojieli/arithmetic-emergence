from pathlib import Path
s=Path('../../round1282/translation/translation.cu').read_text()
s=s.replace(' double *a,*v;', ''' double scaleP[5]={};
 for(int b=1;b<=4;b++){
  double P=0,D=0;
  for(int j=25;j<L-25;j++){
   double r=h*(j/25),tx=(x[j+25]-x[j-25])/(2*h)-x[j]/r,tp=(p[j+25]-p[j-25])/(2*h)-p[j]/r;
   double term=p[b*L+j]*tx-x[b*L+j]*tp;
   P+=term;scaleP[b]+=fabs(term);D+=tx*tx*exp(-.5*r*r/(W*W));
  }
  for(int j=25;j<L-25;j++){
   double r=h*(j/25),tx=(x[j+25]-x[j-25])/(2*h)-x[j]/r;
   p[b*L+j]-=(P/D)*tx*exp(-.5*r*r/(W*W));
  }
 }
 double *a,*v;''')
s=s.replace('    printf(" %.17g %.17g %.17g %.17g",total*h/25,inner*h/25,cross*h/25,norm*h/25);','''    double P=0;
    for(int j=25;j<L-25;j++){
     double r=h*(j/25),tx=(x[j+25]-x[j-25])/(2*h)-x[j]/r,tp=(p[j+25]-p[j-25])/(2*h)-p[j]/r;
     P+=p[b*L+j]*tx-x[b*L+j]*tp;
    }
    printf(" %.17g %.17g %.17g %.17g %.17g",total*h/25,inner*h/25,cross*h/25,norm*h/25,P/scaleP[b]);''')
assert 'P/scaleP' in s
Path('momentum.cu').write_text(s)
