from pathlib import Path
s=Path('swaprun.cpp').read_text().replace('U.x[c][k]+=e*(U.x[c][k]-mu);','''double fx=0;
    for(int j=0;j<5;j++)fx+=.4*cos(4*M_PI*j/5)*pre[0][j][int(round(k*h*4))]*k*h;
    U.x[c][k]+=e*fx*cos(8*M_PI*c/5);''').replace('U.p[c][k]-=e*(U.p[c][k]-mp);','U.p[c][k]+=e*fx*.581688*sin(8*M_PI*c/5);')
s=s.replace('round(50/dt)','round(2/dt)').replace('cos(4*M_PI*c/5),si=sin(4*M_PI*c/5)','cos(8*M_PI*c/5),si=sin(8*M_PI*c/5)')
s=s[:s.index('   cout<<m*dt')]+'''   double y[]={re,im,E};fwrite(y,sizeof(y),1,stdout);}
'''+s[s.index('  if(m)for(int k=round(.6*N)'):]
Path('secondary.cpp').write_text(s)
