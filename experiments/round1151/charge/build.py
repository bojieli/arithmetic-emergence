from pathlib import Path
s=Path('../../round1145/feedback/dynamic.cpp').read_text()
s=s.replace('a[n+i]=x*A*.5*exp(-.5*x*x/(W*W));b[2*n+i]=-sqrt(m2)*a[n+i];','''double amp=x*A*.5*exp(-.5*x*x/(W*W)),theta=atof(argv[7]);
  a[n+i]=amp*cos(theta);a[2*n+i]=amp*sin(theta);
  b[n+i]=sqrt(m2)*a[2*n+i];b[2*n+i]=-sqrt(m2)*a[n+i];''')
s=s[:s.index(' for(int t=0;')]+''' double J0=0,worst=0,bal=0;
 for(int t=0;t<=8000*K;t++){
  double J=0,I=0,T=0,S=0;
'''+s[s.index('  auto step='):]
s=s.replace('double forces[5]', '''double R=i*h;
   T+=dt*m2*R*R*imag(Q*g+2.*S*j);
   double forces[5]''')
s=s.replace('  };\n  step(1);','''   double Jq=a[2*n+i]*b[n+i]-a[n+i]*b[2*n+i];
   double Jz=2*(a[4*n+i]*b[3*n+i]-a[3*n+i]*b[4*n+i]);
   J+=Jq+Jz;S+=Jz;if(i*h<=100)I+=Jq+Jz;
  };
  step(1);''')
s=s.replace('  a.swap(b);','''  if(!t)J0=J;
  else bal+=T;
  worst=max(worst,abs(J/J0-1));
  if(t%K==0)printf("%d %.16g %.16g %.16g %.16g %.16g\\n",t/K,J/J0-1,I/J0,S/J0,bal/J0,worst);
  a.swap(b);''')
Path('charge.cpp').write_text(s)
