from pathlib import Path
s=Path('../../round1153/mixed/mixed.cpp').read_text()
s=s.replace('b[4*n+i]=-sqrt','b[4*n+i]=-atof(argv[9])*sqrt')
i=s.index(' double J0')
j=s.index(' for(int t=',i)
s=s[:i]+''' double m=sqrt(m2),n2=sqrt(m2*r),om=2*asin(dt*m/2),on=2*asin(dt*n2/2);
 double M=cos(om/2),N=cos(on/2),gain[2][3];
 for(int i=0;i<2;i++)for(int j=0;j<3;j++){
  double a=(1-2*i)*om+(2-2*j)*on;
  if(abs(sin(a/2))<1e-8)exit(4);
  gain[i][j]=dt*5*m2*(r+.5)*(j==1?2:1)/(2*sin(a/2));
 }
'''+s[j:]
s=s.replace('double J=0,I=0,T=0,secondary=0;', 'double J=0,I=0,T=0,secondary=0,corr=0;')
i=s.index('   J+=Jq')
j=s.index('  };',i)
s=s[:i]+'''   J+=Jq/dt;secondary+=Jz/dt;
   Z q1(b[n+i],b[2*n+i]),z1(b[3*n+i],b[4*n+i]);
   Z q0(a[n+i],a[2*n+i]),z0(a[3*n+i],a[4*n+i]);
   Z qv=Z(0,1)*(q1-q0)/(dt*m),zv=Z(0,1)*(z1-z0)/(dt*n2);
   Z qm=(q1+q0)/(2*M),zm=(z1+z0)/(2*N);
   Z qa[2]={.5*(qm+qv),.5*(qm-qv)},za[2]={.5*(zm+zv),.5*(zm-zv)};
   for(int k=0;k<2;k++)
    corr+=D[i]*real(qa[k]*(gain[k][0]*za[0]*za[0]+gain[k][1]*za[0]*za[1]+gain[k][2]*za[1]*za[1]));
'''+s[j:]
s=s[:s.index('  if(!t)J0') if '  if(!t)J0' in s else s.index('  if(!t){J0')]+'''  double v[]={J,secondary,corr};fwrite(v,8,3,stdout);
  a.swap(b);
 }
}
'''
Path('dress.cpp').write_text(s)
