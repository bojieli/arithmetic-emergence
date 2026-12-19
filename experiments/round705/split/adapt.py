from pathlib import Path
s=Path('../../round697/passive/test.cpp').read_text()
s=s.replace(' int end=', ''' double speed=atof(argv[5]),s2=speed*speed;
 vector<double> m0(n),m1(n),md(n);
 int end=''').replace('-i*h*v[j*n+i]','-i*h*v[j*n+i]/s2').replace('-R*a-','-R*a/s2-')
s=s.replace('  for(int j=0;j<C;j++)for(int i=1;i<last;i++){','''  fill(m0.begin(),m0.end(),0.);
  fill(m1.begin(),m1.end(),0.);
  for(int j=0;j<C;j++)for(int i=1;i<last;i++){''').replace('    b[l]=','''    m0[i]+=u[l]/C; m1[i]+=d[l]/C;
    b[l]=''')
s=s.replace('  for(int j=0;j<C;j++){','''  for(int i=1;i<last;i++){
   double R=h*i;
   double ax=i>1?m0[i-2]:-m0[i],ay=i>1?m1[i-2]:m1[i];
   md[i]=(8*(m1[i+1]-m1[i-1])+ay-m1[i+2])/(12*h)+m1[i]/R;
   inc[n-1]=0;
   b0[i]=(16*(m0[i-1]+m0[i+1])-ax-m0[i+2]-30*m0[i])/(12*h*h);
   b1[i]=(16*(m1[i-1]+m1[i+1])-ay-m1[i+2]-30*m1[i])/(12*h*h)-2*m1[i]/(R*R);
  }
  for(int j=0;j<C;j++){''').replace('md(n);','md(n),b0(n),b1(n);').replace('   inc[n-1]=0;','')
s=s.replace('double a=l-F,A=k-2*y[i]/(R*R)-','double a=s2*l+(1-s2)*b0[i]-F,A=s2*(k-2*y[i]/(R*R))+(1-s2)*b1[i]-')
s=s.replace('P*P+G*G','P*P+s2*G*G').replace('G*D+P*Q','G*(s2*D+(1-s2)*md[i])+P*Q').replace('z[2]+=chi*s[4];','z[2]+=chi*(s[4]+(1-s2)*s[11]*s[11]/(2*C));')
Path('test.cpp').write_text(s)
