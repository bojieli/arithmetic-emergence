from pathlib import Path
s=Path('../../round131/travel/move.cpp').read_text()
s=s[:s.index(' int nt=')]+''' int nt=40*d,range=law?14:15,L=atoi(argv[8])*5*d,B=L/2+range;
 double ca=atof(argv[9]),wave=.22*sign;
 if(argc>10)nt=atoi(argv[10]);
'''+s[s.index(' Tile tile'):]
s=s[:s.index(' for(int side:')]+'''
 auto shape=[](double x,double radius){
  if(abs(x)>=radius)return pair<double,double>(0,0);
  double t=tau*x/(4*radius),f=cos(t),sq=f*f,p4=sq*sq,p8=p4*p4;
  return pair<double,double>(p8*p8,-4*tau/radius*sin(t)*p8*p4*sq*f);
 };
 for(int w=range;w<range+L;w++){
  double X=(w-B)*dt;auto l=shape(X+5,2.5),m=shape(X-5,2.5),s=shape(X,2);
  for(int i=0;i<125;i++){
   int x=i/25,y=i/5%5,z=i%5;
   double A=.25*(x==a&&y==0)*cos(delta*z),D=.25*(y==b)*cos(delta*mod(z+w-B));
   Z probe=ca*s.first*psi[ii(i,mod(w-B))]*polar(1.,wave*X);
   u[w][i]=A*l.first+D*m.first+probe.real();
   p[w][i]=(c*(-A*l.second+D*m.second)+hypot(omega,c*wave)*probe.imag())/H;
  }
 }
'''+s[s.index(' array<array<int,4>'):s.index(' State ref=')]+'''
 double peak=0;
 auto read=[&](int tick){
  Z zn{},zc{};double mass=0,xm=0;
  for(int w=range;w<L+range;w++){
   int t=mod(w-B);Z amp{};double neutral=0;
   for(int i=0;i<125;i++){double x=u[w][i];neutral+=x/125.;amp+=x*conj(psi[ii(i,t)])*(10/norm2);}
   zn+=polar(dt/20,-delta*t)*neutral;zc+=polar(dt/20,-delta*t)*norm(amp);
   mass+=dt*norm(amp);xm+=dt*norm(amp)*(w-B)*dt;
  }
  cout<<setprecision(17)<<tick<<' '<<peak<<' '<<zn.real()<<' '<<zn.imag()<<' '<<zc.real()<<' '<<zc.imag()<<' '<<mass<<' '<<(mass>1e-15?xm/mass:0)<<endl;
 };
 for(int n=0;n<=nt;n++){
  int lo=0,hi=2*range+L-1;
  for(int j=0;j<range;j++){u[j]=u[j+L];u[j+range+L]=u[j+range];}
'''+s[s.index('  double gn=g'):].replace('if(peak>1)abort();','''if(peak>1)abort();
  if(argc>10 && n<2){fwrite(u.data()+range,sizeof(Row),L,stdout);if(n==1)break;}
  if(argc==10&&(n==0||n==12*d||n==24*d||n==32*d||n==nt))read(n);
  if(n==nt)break;''')
Path('encounter.cpp').write_text(s)
