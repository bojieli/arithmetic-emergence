from pathlib import Path
s=Path('combined.cpp').read_text()
a=s.index('   u[a0]=(r-1)');b=s.index('  }\n }',a)
s=s[:a]+'''   double cutoff=1-S((fabs(X)-72)/24);
   u[a0]=(r-1)*Z;p[a0]=sqrt(B)*(r-1)*V/32;
   for(int mode=0;mode<2;mode++){
    double mass=mode?m:m0,width=sqrt(B*256/mass);
    double phi=-atof(argv[14])*.5*X*X/(width*width);
    double fac=cutoff*A*atof(argv[9])*sqrt(12/width)*exp(-.5*X*X/(width*width));
    double c=cr[mode][j],s0=si[mode][j];
    u[a0]+=fac*(cos(phi)*c-sin(phi)*s0);
    p[a0]+=mass*fac*(sin(phi)*c+cos(phi)*s0);
   }
'''+s[b:]
Path('focus.cpp').write_text(s)
s=Path('base.py').read_text().replace('h,a,r,abelian','h,d,r,chirp').replace('h,a,1,abelian','h,d,1,chirp').replace('A=a,r=r,abelian=abelian','div=d,r=r,chirp=chirp')
s=s.replace("'A','r','abelian'","'div','r','chirp'").replace('  rows.append(rec);','''  rec.update(restRet=min(s[w,17]),relative=min(z[w,17]*z[w,18]/z[0,18]),restRelative=min(s[w,17]*s[w,18]/s[0,18]))
  rows.append(rec);''')
Path('score.py').write_text(s)
