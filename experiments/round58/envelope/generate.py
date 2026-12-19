from pathlib import Path
s=Path('../../round57/capture/capture.cu').read_text().replace('int t,double center){','int t,double center,int prev,int phases){')
s=s.replace('if(fabs(d)>RADIUS)return;', '''double g=1/sqrt(1-.35*.35/1.01),co=g*(d+.35*.2*prev),proper=g*(-.2*prev-.35*d/1.01);
 if(fabs(d)>8)return;
 double omega=sqrt(1.1+(t==0?.25*1.03355201:0));
 int offset=t==0?phases%2:phases/2;
 double amp=.01*exp(-.05*co*co/1.01)*cos(omega*proper+pi*.5*offset);''').replace('+=.01*exp(-.05*d*d)*C','+=amp*C')
s=s.replace('for(int mode=0;mode<2;mode++){','for(int ph=0;ph<4;ph++)for(int mode=0;mode<2;mode++){')
s=s.replace('N,d1,t,center[0]);if(atoi(argv[2]))','N,d1,t,center[t],0,ph);').replace('N,d2,t,center[0]);','N,d2,t,center[t],1,ph);')
s=s.replace('RADIUS,atoi(argv[2]),mode','8,ph,mode')
assert 'RADIUS' not in s and 'argv[2]' not in s and '+=amp*C' in s
Path('test.cu').write_text(s)
